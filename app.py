import os
from flask import Flask, request, session, redirect, url_for, render_template
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "dev-secret-key-change-in-prod")

# In-memory user store with hashed passwords (demo only)
users = {
    "admin": {
        "password": generate_password_hash("admin123"),
        "role": "admin"
    },
    "student": {
        "password": generate_password_hash("student123"),
        "role": "user"
    }
}


@app.route("/")
def index():
    if "username" in session:
        return redirect(url_for("dashboard"))
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        if not username or not password:
            return render_template("login.html", error="Username and password are required."), 400

        user = users.get(username)
        if user and check_password_hash(user["password"], password):
            session["username"] = username
            session["role"] = user["role"]
            return redirect(url_for("dashboard"))

        return render_template("login.html", error="Invalid username or password."), 401

    return render_template("login.html", error=None)


@app.route("/dashboard")
def dashboard():
    if "username" not in session:
        return "Login required (401 Unauthorized)", 401

    return render_template(
        "dashboard.html",
        username=session["username"],
        role=session["role"]
    )


@app.route("/admin")
def admin():
    if "username" not in session:
        return "Login required (401 Unauthorized)", 401

    if session.get("role") != "admin":
        return "Forbidden: Admin access only (403 Forbidden)", 403

    return render_template("admin.html", username=session["username"])


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)
