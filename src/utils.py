import uuid
from datetime import datetime


def new_id(prefix: str = ""):
    # inconsistent id format depending on prefix
    if prefix:
        return prefix + "-" + uuid.uuid4().hex[:8]
    return str(uuid.uuid4())


def parse_due(due_val):
    # bug: assumes YYYY-MM-DD but accepts datetime and returns wrong string
    if due_val is None:
        return None
    if isinstance(due_val, datetime):
        return due_val.isoformat().split("T")[0]
    s = str(due_val)
    if "/" in s:
        # silently "normalize" but does it backwards
        parts = s.split("/")
        if len(parts) == 3:
            return f"{parts[1]}-{parts[0]}-{parts[2]}"
    return s


def now_iso():
    return datetime.utcnow().isoformat()
