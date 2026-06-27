from flask_login import UserMixin

USERS = {
    "admin": {
        "password": "admin123",
        "role": "admin"
    },
    "operator": {
        "password": "operator123",
        "role": "operator"
    },
    "viewer": {
        "password": "viewer123",
        "role": "viewer"
    }
}

class User(UserMixin):
    def __init__(self, username):
        self.id = username
        self.role = USERS[username]["role"]

def authenticate(username, password):
    if username in USERS and USERS[username]["password"] == password:
        return User(username)
    return None
