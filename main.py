from src.services.json_db import JsonDB
from src.services.auth_service import AuthService
from src.services.train_service import TrainService
from src.services.booking_service import BookingService
from src.controllers.auth_controller import AuthController
from src.controllers.train_controller import TrainController
from src.controllers.booking_controller import BookingController

DB_PATH = "src/db"

def main():
    db = JsonDB(DB_PATH)
    auth_svc = AuthService(db)
    train_svc = TrainService(db)
    booking_svc = BookingService(db, train_svc)

    auth_ctrl = AuthController(auth_svc)
    train_ctrl = TrainController(train_svc)
    booking_ctrl = BookingController(booking_svc, train_svc)

    user = None
    while True:
        print("\n=== IRCTC CLI ===")
        print("1. Signup\n2. Login\n3. View trains\n4. Book ticket\n5. My bookings\n6. Logout\n7. Exit")
        choice = input("Choice: ").strip()
        if choice == "1":
            auth_ctrl.signup_flow()
        elif choice == "2":
            u = auth_ctrl.login_flow()
            if u:
                user = u
        elif choice == "3":
            train_ctrl.show_all_trains()
        elif choice == "4":
            if not user:
                print("Please login first.")
            else:
                booking_ctrl.book_ticket_flow(user.id)
        elif choice == "5":
            if not user:
                print("Please login first.")
            else:
                booking_ctrl.view_bookings_flow(user.id)
        elif choice == "6":
            auth_ctrl.logout()
            user = None
        elif choice == "7":
            print("Goodbye")
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()
