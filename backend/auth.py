import sqlite3
from flask import Blueprint, request, jsonify, session

# Blueprint for authentication routes
auth_bp = Blueprint("auth", __name__)

# Enable sessions (ensure app.secret_key is set in app.py)
# app.secret_key = "your_secret_key"

# Connect to SQLite database
def get_db():
    import os
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    DB_PATH = os.path.join(BASE_DIR, "database.db")
    print("🟡 USING DATABASE FILE:", DB_PATH)

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


# -------------------------
# REGISTER ROUTE
# -------------------------
@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.json
    name = data["name"]
    email = data["email"]
    password = data["password"]
    role = data.get("role", "farmer")  # default role = farmer

    conn = get_db()
    cur = conn.cursor()

    try:
        cur.execute(
            "INSERT INTO users (name, email, password, role) VALUES (?, ?, ?, ?)",
            (name, email, password, role)
        )
        conn.commit()
        return jsonify(success=True, message="Registration successful")
    except sqlite3.IntegrityError:
        return jsonify(success=False, message="Email already exists")

# -------------------------
# LOGIN ROUTE
# -------------------------
@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.json
    email = data["email"]
    password = data["password"]

    conn = get_db()
    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM users WHERE email=? AND password=?",
        (email, password)
    )
    user = cur.fetchone()

    if user:
        # Save info in session
        session["user"] = user["email"]
        session["role"] = user["role"]
        session["name"] = user["name"]

        return jsonify(
            success=True,
            user={"name": user["name"], "email": user["email"], "role": user["role"]}
        )
    else:
        return jsonify(success=False, message="Invalid credentials")

# -------------------------
# CHECK SESSION ROUTE
# -------------------------
@auth_bp.route("/check-session", methods=["GET"])
def check_session():
    if "user" in session:
        return jsonify(
            logged_in=True,
            user={"name": session["name"], "email": session["user"], "role": session["role"]}
        )
    else:
        return jsonify(logged_in=False)

# -------------------------
# LOGOUT ROUTE
# -------------------------
@auth_bp.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return jsonify(success=True, message="Logged out successfully")
