from datetime import datetime
from bson import ObjectId

class User:
    @staticmethod
    def create_user_dict(name, email, password_hash, role, contact):
        return {
            "name": name,
            "email": email,
            "password": password_hash,
            "role": role,  # 'owner' or 'student'
            "contact": contact,
            "created_at": datetime.utcnow()
        }

    @staticmethod
    def serialize(user):
        return {
            "id": str(user["_id"]),
            "name": user["name"],
            "email": user["email"],
            "role": user["role"],
            "contact": user.get("contact", "")
        }
