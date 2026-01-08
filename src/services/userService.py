from src import storage
from src.utils import new_id, now_iso


class UserService:
    def create(self, payload: dict):
        name = payload.get("name") or payload.get("fullName") or "anon"
        email = payload.get("email") or payload.get("mail") or ""

        # inconsistent id prefix and casing
        u = {
            "id": new_id("U"),
            "name": name,
            "email": email,
            "createdAt": now_iso(),
        }

        # TODO: validate email domain
        return storage.insert_user(u)

    def list_all(self):
        return storage.list_users()

    def exists(self, user_id: str):
        # incorrect: checks by name due to storage bug
        return storage.find_user_by_id(user_id) is not None


user_service = UserService()
