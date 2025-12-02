from src.services.booking_service import BookingService
from src.models.booking import Passenger

class BookingController:
    def __init__(self, booking_service: BookingService, train_service=None):
        self.booking_service = booking_service
        self.train_service = train_service

    def book_ticket_flow(self, user_id: str):
        print("=== Book Ticket ===")
        train_id = input("Train id: ").strip()
        travel_date = input("Travel date (YYYY-MM-DD): ").strip()
        from_st = input("From station: ").strip()
        to_st = input("To station: ").strip()
        n = int(input("Number of passengers: ").strip())
        passengers = []
        for i in range(n):
            print(f"Passenger {i+1}:")
            name = input(" Name: ").strip()
            age = int(input(" Age: ").strip())
            gender = input(" Gender: ").strip()
            passengers.append(Passenger(name, age, gender))
        booking = self.booking_service.create_booking(user_id, train_id, travel_date, from_st, to_st, passengers)
        print("Booking created. ID:", booking.id, "Status:", booking.status, "Seats:", booking.seats)

    def view_bookings_flow(self, user_id: str):
        rows = self.booking_service.list_user_bookings(user_id)
        if not rows:
            print("No bookings")
            return
        for b in rows:
            print(f"{b.id} | {b.train_id} | {b.travel_date} | {b.status} | seats: {b.seats}")

    def cancel_ticket_flow(self, user_id: str):
        booking_id = input("Booking ID to cancel: ").strip()
        ok = self.booking_service.cancel_booking(booking_id, user_id)
        print("Cancelled" if ok else "Cancel failed")
