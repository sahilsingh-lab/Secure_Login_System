import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:

    SECRET_KEY = os.environ.get(
        "SECRET_KEY", "this_is_a_demo_secret_key_change_in_production"
    )

    SQLALCHEMY_DATABASE_URI = "sqlite:///" + os.path.join(
        BASE_DIR, "instance", "users.db"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    SESSION_PERMANENT = False

    REMEMBER_COOKIE_DURATION = 86400 * 7
