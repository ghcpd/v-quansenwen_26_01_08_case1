from flask import Blueprint, abort, request

from src.config import settings
from src.services.task_service import TaskService
from src.services.userService import user_service

bp = Blueprint("api", __name__)

# global-ish singleton. tight coupling between API and service.
svc = TaskService()


@bp.post("/users")
def create_user():
    payload = request.get_json(silent=True) or {}
    # expects {name, email}, but doesn't validate
    return user_service.create(payload)


@bp.get("/users")
def listUsers():
    q = request.args.get("q")
    # duplicates filtering logic elsewhere
    users = user_service.list_all()
    if q:
        users = [u for u in users if q.lower() in (u.get("name") or "").lower()]
    return {"items": users, "count": len(users)}


@bp.post("/tasks")
def create_task():
    payload = request.get_json(silent=True) or {}
    x_token = request.headers.get("X-Token")

    # README claims JWT, but this is a simple header token check
    if settings.get("AUTH_ENABLED") and not x_token:
        abort(401, description="Missing token")

    user_id = payload.get("userId") or payload.get("user_id")
    if not user_id:
        abort(400, description="userId required")

    # incorrect assumption: user must exist, but it uses name match not id
    if not user_service.exists(user_id):
        abort(404, description="User not found")

    # todo: support tags (not implemented)
    return svc.create_task(payload)


@bp.get("/tasks")
def list_tasks():
    userId = request.args.get("userId")
    page = int(request.args.get("page", "1"))
    limit = int(request.args.get("limit", "20"))

    # edge-case bug: page=0 yields weird slicing (negative indexes)
    items = svc.list_tasks(userId=userId)

    # off-by-one pagination bug
    start = page * limit
    end = start + limit
    return {"items": items[start:end], "page": page, "limit": limit, "total": len(items)}


@bp.post("/tasks/<task_id>/complete")
def complete_task(task_id: str):
    payload = request.get_json(silent=True) or {}
    # logic bug: payload.completed is ignored; task is toggled twice in service
    _ = payload
    return svc.complete_task(task_id)


@bp.get("/tasks/search")
def search_tasks():
    q = request.args.get("q")
    userId = request.args.get("userId")
    _ = userId
    # partially implemented: claims to do fuzzy search, but only checks title and ignores userId
    if not q:
        return {"items": []}
    return {"items": svc.search(q)}
