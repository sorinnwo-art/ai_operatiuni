from flask import Flask, render_template, request, redirect, session
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from flask_wtf.csrf import CSRFProtect
from markupsafe import escape

from auth import auth

app = Flask(__name__)
app.secret_key = "super_secret_key"

# CSRF
csrf = CSRFProtect(app)

# Rate limiting
limiter = Limiter(get_remote_address, app=app)

app.register_blueprint(auth)

@app.route("/")
def index():
    return redirect("/dashboard")

@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect("/login")
    safe_user = escape(session["user"])
    return f"Salut, {safe_user}! Dashboard securizat."

# limităm login-ul
@limiter.limit("5 per minute")
@app.route("/login", methods=["GET", "POST"])
def login_redirect():
    return redirect("/login")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
