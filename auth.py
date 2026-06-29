from flask_login import UserMixin


class User(UserMixin):

    def __init__(self, data):

        self.id = data["id"]
        self.username = data["username"]
        self.email = data["email"]
        self.secret_key = data["secret_key"]
