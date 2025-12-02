from src.services.auth_service import AuthService

class AuthController:
    def __init__(self, auth_service: AuthService):
        self.auth_service = auth_service
        self.current_user = None

    def signup_flow(self):
        print("=== Signup ===")
        username = input("Username: ").strip()
        email = input("Email: ").strip()
        password = input("Password: ").strip()
        phone = input("Phone (optional): ").strip() or None
        try:
            user = self.auth_service.signup(username, email, password, phone)
            print(f"Signed up: {user.username} (id={user.id})")
        except Exception as e:
            print("Signup failed:", e)

    def login_flow(self):
        print("=== Login ===")
        who = input("Username or Email: ").strip()
        pwd = input("Password: ").strip()
        try:
            user = self.auth_service.login(who, pwd)
            self.current_user = user
            print(f"Logged in as {user.username}")
            return user
        except Exception as e:
            print("Login failed:", e)
            return None

    def logout(self):
        if self.current_user:
            print("Logged out", self.current_user.username)
            self.current_user = None
        else:
            print("No user logged in")
