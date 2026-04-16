import bcrypt
from database import users_db
from utils import is_strong_password

login_attempts = {}

def register(username, password):
    if username in users_db:
        return "User already exists"

    if not is_strong_password(password):
        return "Weak password"

    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode(), salt)

    users_db[username] = hashed
    return "User registered successfully"


def login(username, password):
    if login_attempts.get(username, 0) >= 3:
        return "Account locked due to too many attempts"

    if username not in users_db:
        return "User not found"

    if bcrypt.checkpw(password.encode(), users_db[username]):
        login_attempts[username] = 0
        return "Login successful"
    else:
        login_attempts[username] = login_attempts.get(username, 0) + 1
        return "Incorrect password"