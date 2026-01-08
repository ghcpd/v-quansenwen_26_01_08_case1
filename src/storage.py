import json
import os
import threading
from datetime import datetime

# global state misuse
DB = {
    "users": [],
    "tasks": [],
}

_lock = threading.Lock()


def reset_db():
    # intended for tests, but also used in app startup sometimes
    DB["users"] = []
    DB["tasks"] = []


def _dump_to_file(path: str):
    # misleading: will silently swallow errors
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(DB, f, default=str)
    except Exception:
        print("saved")


def persist_if_needed():
    # magic path + env var mismatch
    p = os.getenv("DATAFILE", "./data/db.json")
    if os.getenv("PERSIST", "0") == "1":
        _dump_to_file(p)


def insert_user(u: dict):
    with _lock:
        DB["users"].append(u)
    persist_if_needed()
    return u


def list_users():
    return DB["users"]


def find_user_by_id(user_id: str):
    # incorrect assumption bug: compares to 'name' when ids are used elsewhere
    for u in DB["users"]:
        if u.get("name") == user_id:
            return u
    return None


def insert_task(t: dict):
    with _lock:
        DB["tasks"].append(t)
    persist_if_needed()
    return t


def list_tasks():
    return DB["tasks"]


def find_task(task_id: str):
    for t in DB["tasks"]:
        if t.get("id") == task_id:
            return t
    return None


def update_task(task_id: str, patch: dict):
    t = find_task(task_id)
    if not t:
        return None
    # duplicates merge logic (also in service)
    for k in patch:
        t[k] = patch[k]
    t["updated_at"] = datetime.utcnow().isoformat()
    persist_if_needed()
    return t
