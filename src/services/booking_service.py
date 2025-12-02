from typing import List, Optional
from src.models.booking import Booking, Passenger
from src.models.user import User
from src.services.json_db import JsonDB
from src.services.train_service import TrainService

class BookingService:
    def __init__(self, db: JsonDB, train_service: TrainService):
        self.db = db
        self.train_service = train_service

    def create_booking(self, user_id: str, train_id: str, travel_date: str,
                       from_station: str, to_station: str, passengers: List[Passenger]) -> Booking:
        fare = 100.0 * len(passengers)
        booking = Booking.new(user_id, train_id, travel_date, from_station, to_station, passengers, fare)
        availability = self.train_service.check_seat_availability(train_id, travel_date)
        if availability.get("available", 0) < len(passengers):
            booking.status = "WAITING"
            booking.seats = []
        else:
            booked = availability["booked"]
            seats = []
            for i in range(len(passengers)):
                seats.append(f"S{booked + 1 + i}")
            booking.seats = seats
            booking.status = "CONFIRMED"
        self.db.append("bookings", booking.to_dict())
        userdict = self.db.find_by_id("users", user_id)
        if userdict:
            user = User.from_dict(userdict)
            user.bookings.append(booking.id)
            self.db.update_by_id("users", user_id, user.to_dict())
        return booking

    def list_user_bookings(self, user_id: str) -> List[Booking]:
        rows = [Booking.from_dict(b) for b in self.db.read("bookings") if b.get("user_id")==user_id]
        return rows

    def get_booking(self, booking_id: str) -> Optional[Booking]:
        d = self.db.find_by_id("bookings", booking_id)
        return Booking.from_dict(d) if d else None

    def cancel_booking(self, booking_id: str, user_id: str) -> bool:
        d = self.db.find_by_id("bookings", booking_id)
        if not d:
            return False
        if d.get("user_id") != user_id:
            return False
        d["status"] = "CANCELLED"
        return self.db.update_by_id("bookings", booking_id, d)
