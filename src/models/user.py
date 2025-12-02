from dataclasses import dataclass, field
from typing import List, Optional
import uuid

@dataclass
class User:
    id: str
    username: str
    email: str
    password_hash: str
    phone: Optional[str] = None
    bookings: List[str] = field(default_factory=list)

    @staticmethod
    def new(username: str, email: str, password_hash: str, phone: Optional[str] = None) -> "User":
        return User(id=uuid.uuid4().hex, username=username, email=email, password_hash=password_hash, phone=phone)

    @staticmethod
    def from_dict(d: dict) -> "User":
        return User(
            id=d["id"],
            username=d["username"],
            email=d["email"],
            password_hash=d["password_hash"],
            phone=d.get("phone"),
            bookings=d.get("bookings", []),
        )

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "username": self.username,
            "email": self.email,
            "password_hash": self.password_hash,
            "phone": self.phone,
            "bookings": self.bookings,
        }
