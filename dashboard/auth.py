import bcrypt
from flask import Blueprint, render_template, request, redirect, session

auth = Blueprint("auth", __name__)

def hash_password(password):
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

def check_password(password, hashed):
    return bcrypt.checkpw(password.encode(), hashed.encode())

@auth.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        # exemplu simplu de user
        if username == "admin":
            stored_hash = "$2b$12$abcdefghijklmnopqrstuv"  # pune hash-ul tău real aici
            if check_password(password, stored_hash):
                session["user"] = "admin"
                return redirect("/dashboard")

        return "Login invalid"

    return render_template("login.html")

@auth.route("/logout")
def logout():
    session.clear()
    return redirect("/login")
