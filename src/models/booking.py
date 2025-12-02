from dataclasses import dataclass
from typing import List, Optional
import uuid
from datetime import datetime

@dataclass
class Passenger:
    name: str
    age: int
    gender: str
    seat_pref: Optional[str] = None

    def to_dict(self):
        return {"name": self.name, "age": self.age, "gender": self.gender, "seat_pref": self.seat_pref}

    @staticmethod
    def from_dict(d):
        return Passenger(d["name"], d["age"], d["gender"], d.get("seat_pref"))

@dataclass
class Booking:
    id: str
    user_id: str
    train_id: str
    travel_date: str
    from_station: str
    to_station: str
    passengers: List[Passenger]
    booked_on: str
    status: str
    seats: List[str]
    fare: float

    @staticmethod
    def new(user_id, train_id, travel_date, from_station, to_station, passengers, fare):
        return Booking(
            id=uuid.uuid4().hex,
            user_id=user_id,
            train_id=train_id,
            travel_date=travel_date,
            from_station=from_station,
            to_station=to_station,
            passengers=passengers,
            booked_on=datetime.utcnow().isoformat(),
            status="CONFIRMED",
            seats=[],
            fare=fare
        )

    def to_dict(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "train_id": self.train_id,
            "travel_date": self.travel_date,
            "from_station": self.from_station,
            "to_station": self.to_station,
            "passengers": [p.to_dict() for p in self.passengers],
            "booked_on": self.booked_on,
            "status": self.status,
            "seats": self.seats,
            "fare": self.fare
        }

    @staticmethod
    def from_dict(d):
        return Booking(
            id=d["id"],
            user_id=d["user_id"],
            train_id=d["train_id"],
            travel_date=d["travel_date"],
            from_station=d["from_station"],
            to_station=d["to_station"],
            passengers=[Passenger.from_dict(p) for p in d.get("passengers", [])],
            booked_on=d.get("booked_on"),
            status=d.get("status", "CONFIRMED"),
            seats=d.get("seats", []),
            fare=d.get("fare", 0.0)
        )
