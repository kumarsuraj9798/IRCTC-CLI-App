from typing import Optional
from src.models.user import User
from src.services.json_db import JsonDB
import bcrypt

class AuthService:
    def __init__(self, db: JsonDB):
        self.db = db

    def signup(self, username: str, email: str, password: str, phone: Optional[str] = None) -> User:
        users = [User.from_dict(u) for u in self.db.read("users")]
        for u in users:
            if u.email == email:
                raise ValueError("Email already exists")
            if u.username == username:
                raise ValueError("Username already exists")
        password_hash = self.hash_password(password)
        user = User.new(username, email, password_hash, phone)
        self.db.append("users", user.to_dict())
        return user

    def login(self, username_or_email: str, password: str) -> User:
        for udata in self.db.read("users"):
            if udata["email"] == username_or_email or udata["username"] == username_or_email:
                if self.verify_password(password, udata["password_hash"]):
                    return User.from_dict(udata)
                else:
                    raise ValueError("Invalid password")
        raise ValueError("User not found")

    def hash_password(self, password: str) -> str:
        hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
        return hashed.decode()

    def verify_password(self, password: str, password_hash: str) -> bool:
        return bcrypt.checkpw(password.encode(), password_hash.encode())

    def get_user(self, user_id: str) -> Optional[User]:
        d = self.db.find_by_id("users", user_id)
        return User.from_dict(d) if d else None
