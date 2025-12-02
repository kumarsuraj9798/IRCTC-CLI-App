
---

# 🚆 IRCTC Terminal App (Python)

*A terminal-based train booking system built with Python & JSON storage.*

This project is designed to help you learn **Python OOP**, **layered architecture**, **JSON-based storage**, and **clean code structuring**.
Perfect for beginners and intermediate developers building terminal apps.

---

# 📁 Project Structure

```
irctc-app/
│
├── src/
│   ├── main.py
│   │
│   ├── models/
│   │   ├── user.py
│   │   ├── train.py
│   │   ├── booking.py
│   │   └── seat.py
│   │
│   ├── services/
│   │   ├── db_service.py
│   │   ├── auth_service.py
│   │   ├── train_service.py
│   │   ├── booking_service.py
│   │   └── notification_service.py
│   │
│   ├── controllers/
│   │   ├── cli_controller.py
│   │   ├── auth_controller.py
│   │   ├── train_controller.py
│   │   └── booking_controller.py
│   │
│   ├── utils/
│   │   ├── validators.py
│   │   ├── helpers.py
│   │   └── constants.py
│   │
│   ├── db/
│   │   ├── users.json
│   │   ├── trains.json
│   │   └── bookings.json
│   │
│   └── tests/
│       ├── test_auth.py
│       ├── test_train.py
│       └── test_booking.py
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

# 📌 App Overview

```
main.py
   └── CLIController
         ├── AuthController
         ├── TrainController
         └── BookingController
                └── Services
                       └── JsonDB (JSON database)
```

The flow is simple:

* User interacts with **controllers**
* Controllers call **services**
* Services load/save JSON using **JsonDB**

---

# 🟦 main.py (Entry Point)

Handles:

✔ Starting the app
✔ Menu loop
✔ Connecting all controllers + services

```python
def main():
    # create db + services + controllers
    # cli.run()
```

---

# 🟩 Models (`models/`)

Data representation using Python `dataclasses`.

---

## 🧑 `User`

Attributes:

* id, username, email, password_hash
* phone, bookings

Methods:

```python
to_dict()
from_dict()
```

---

## 🚆 `Train`, `Coach`, `ScheduleEntry`

Define routes, coaches, timings.

---

## 🎫 `Booking`, `Passenger`

Stores booking info, seat numbers, fare, etc.

---

# 🟨 Services (`services/`)

Services contain **business logic only** (no printing).

---

## 🗄 JsonDB (db_service.py)

Handles JSON file operations:

```python
read()
write()
append()
find_by_id()
update_by_id()
```

---

## 🔐 AuthService

Handles:

* signup()
* login()
* password hashing
* session (logged in user)

---

## 🚄 TrainService

Provides:

* list_trains()
* search_by_route()
* get_train()
* check_seat_availability()

---

## 🎟 BookingService

Handles:

* create_booking()
* cancel_booking()
* list_user_bookings()
* seat allocation
* fare calculation

---

# 🟥 Controllers (`controllers/`)

UI layer → handles input/output.

---

## 🔐 AuthController

* signup_flow()
* login_flow()
* logout()

---

## 🚆 TrainController

* search_trains_flow()
* show_train_schedule(train_id)

---

## 🎟 BookingController

* book_ticket_flow()
* cancel_ticket_flow()
* view_bookings_flow()

---

# 🟧 Database Files (`db/`)

### `users.json`

```
[]
```

### `trains.json`

```json
[
  {
    "id": "train-123",
    "number": "12345",
    "name": "Express A",
    "source": "DELHI",
    "destination": "PATNA",
    "schedule": [
      {"station":"DELHI","arrival": null,"departure":"06:00","day_offset": 0}
    ],
    "coaches": [
      {"coach_id":"A1", "coach_type":"3A", "total_seats":64, "available_seats":64}
    ]
  }
]
```

### `bookings.json`

```
[]
```

---

# ▶️ How the App Works (Example Flow)

1. Run:

   ```
   python src/main.py
   ```

2. Menu options appear:

   ```
   1. Login
   2. Signup
   3. View Trains
   4. Book Ticket
   5. My Bookings
   6. Logout
   7. Exit
   ```

3. Controller handles input → Service executes logic → JSON updated.

---

# 🔧 Installation

### 1️⃣ Clone project

```
git clone <repo-url>
cd irctc-app
```

### 2️⃣ Install dependencies

```
pip install -r requirements.txt
```

### 3️⃣ Run app

```
python src/main.py
```

---

# 🔍 requirements.txt

```
bcrypt
python-dateutil
pytest
```

---

# 🧪 Tests (`tests/`)

Use `pytest`:

```
pytest src/tests/
```

---

# 🚀 Recommended Learning Order

1. Implement **models**
2. Implement **JsonDB**
3. Build **AuthService**
4. Build **TrainService**
5. Build **BookingService**
6. Implement **controllers**
7. Write **main.py**
8. Add tests

---

# ✨ Future Improvements

* PNR generation
* Dynamic seat mapping
* Waiting list system
* Admin panel (add/update trains)
* SQLite database instead of JSON
* TUI (Text UI via `rich` or `curses`)
* Web version using Flask or Django

---

# 🎯 Conclusion

This project is a great practice for:

✔ Python OOP
✔ Clean architecture
✔ JSON-based storage
✔ Command-line UI development
✔ Understanding service/controller layers

---

Just tell me!
