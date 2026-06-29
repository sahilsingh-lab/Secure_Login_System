from flask import Flask, render_template, request, redirect, url_for, flash

from flask_login import (
    LoginManager,
    login_user,
    logout_user,
    login_required,
    current_user,
)

from flask_bcrypt import Bcrypt

from flask_wtf.csrf import CSRFProtect

from werkzeug.security import check_password_hash

import pyotp
import qrcode
import os
import re


from database import (
    init_db,
    create_user,
    get_user_by_email,
    get_user_by_id,
    update_failed_attempts,
    lock_user,
    enable_2fa,
)

from auth import User

app = Flask(__name__)


app.secret_key = "a9f7x2_secure_auth_2026_random"


# Security Settings

app.config["SESSION_COOKIE_HTTPONLY"] = True

app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

app.config["REMEMBER_COOKIE_HTTPONLY"] = True


bcrypt = Bcrypt(app)


csrf = CSRFProtect(app)


login_manager = LoginManager(app)

login_manager.login_view = "login"


if not os.path.exists("instance"):
    os.makedirs("instance")


if not os.path.exists("static/qrcodes"):
    os.makedirs("static/qrcodes")


init_db()


@login_manager.user_loader
def load_user(user_id):

    user = get_user_by_id(user_id)

    if user:

        return User(user)

    return None


def check_password_strength(password):

    if len(password) < 8:

        return False

    if not re.search("[A-Z]", password):

        return False

    if not re.search("[a-z]", password):

        return False

    if not re.search("[0-9]", password):

        return False

    if not re.search("[@$!%*?&]", password):

        return False

    return True


@app.route("/")
def home():

    return redirect(url_for("login"))


@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"]

        email = request.form["email"]

        password = request.form["password"]

        if not check_password_strength(password):

            flash(
                "Password must contain 8 characters, uppercase, lowercase, number and special character",
                "danger",
            )

            return redirect(url_for("register"))

        secret = pyotp.random_base32()

        try:

            create_user(username, email, password, secret)

            flash("Account created successfully", "success")

            return redirect(url_for("login"))

        except:

            flash("User already exists", "danger")

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]

        password = request.form["password"]

        user = get_user_by_email(email)

        if not user:

            flash("Invalid credentials", "danger")

            return render_template("login.html")

        if user["is_locked"]:

            flash("Account locked due to multiple failed attempts", "danger")

            return render_template("login.html")

        if check_password_hash(user["password"], password):

            update_failed_attempts(email, 0)

            login_user(User(user), remember=True)

            if user["two_factor_enabled"]:

                return redirect(url_for("verify_2fa"))

            else:

                return redirect(url_for("setup_2fa"))

        else:

            attempts = user["failed_attempts"] + 1

            update_failed_attempts(email, attempts)

            if attempts >= 5:

                lock_user(email)

            flash("Invalid credentials", "danger")

    return render_template("login.html")


@app.route("/setup-2fa")
@login_required
def setup_2fa():

    secret = current_user.secret_key

    uri = pyotp.TOTP(secret).provisioning_uri(
        name=current_user.email, issuer_name="SecureAuthSystem"
    )

    qr = qrcode.make(uri)

    path = f"static/qrcodes/{current_user.id}.png"

    qr.save(path)

    return render_template("setup_2fa.html", qr_code=path)


@app.route("/verify-2fa", methods=["GET", "POST"])
@login_required
def verify_2fa():

    if request.method == "POST":

        code = request.form["code"]

        totp = pyotp.TOTP(current_user.secret_key)

        if totp.verify(code):

            enable_2fa(current_user.id)

            return redirect(url_for("dashboard"))

        flash("Invalid OTP", "danger")

    return render_template("verify_2fa.html")


@app.route("/dashboard")
@login_required
def dashboard():

    return render_template("dashboard.html", user=current_user)


@app.route("/logout")
@login_required
def logout():

    logout_user()

    return redirect(url_for("login"))


if __name__ == "__main__":

    app.run(debug=True)


@app.after_request
def security_headers(response):

    response.headers["X-Content-Type-Options"] = "nosniff"

    response.headers["X-Frame-Options"] = "DENY"

    response.headers["X-XSS-Protection"] = "1; mode=block"

    response.headers["Content-Security-Policy"] = (
        "default-src 'self' https://cdn.jsdelivr.net"
    )

    return response
