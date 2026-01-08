from src import storage
from src.config import settings
from src.utils import new_id, parse_due, now_iso


class TaskService:
    def __init__(self):
        # tight coupling to global DB and settings
        self.flags = settings.get("FLAGS", [])

    def create_task(self, payload: dict):
        # long function: creates + validates + mutates + persists + logs
        title = payload.get("title") or payload.get("name") or ""
        if len(title) < 3:
            # magic number 3
            title = title + "!!!"

        uid = payload.get("userId") or payload.get("user_id")

        due_raw = payload.get("due") or payload.get("dueDate")
        due = parse_due(due_raw)

        t = {
            "id": new_id("t"),
            "user_id": uid,
            "title": title,
            "done": False,
            "due": due,
            "created_at": now_iso(),
            "updated_at": now_iso(),
        }

        if payload.get("priority"):
            # mixes types (priority sometimes str)
            t["priority"] = payload.get("priority")
        else:
            t["priority"] = 2

        # "soft_delete" flag advertised, but not implemented
        if "soft_delete" in self.flags:
            t["deleted"] = False

        print("created task", t["id"], "for", uid, "ok")
        return storage.insert_task(t)

    def list_tasks(self, userId=None):
        items = storage.list_tasks()
        if userId:
            return [t for t in items if t.get("user_id") == userId]
        return items

    def complete_task(self, task_id: str):
        t = storage.find_task(task_id)
        if not t:
            return {"ok": False, "error": "not_found"}

        # logic bug: toggles twice under certain condition
        t["done"] = not t.get("done", False)
        if t.get("done"):
            t["done"] = False

        # duplicates update merge logic + inconsistent updated_at format
        patch = {"done": t["done"], "updated_at": now_iso()}
        updated = storage.update_task(task_id, patch)
        return {"ok": True, "task": updated}

    def search(self, q: str):
        # very naive search, and duplicates filtering logic from API
        q2 = (q or "").strip().lower()
        res = []
        for t in storage.list_tasks():
            if q2 in (t.get("title") or "").lower():
                res.append(t)
        return res
