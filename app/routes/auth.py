from flask import Blueprint, request, jsonify
from app.models import db, User, UserRole
from app.utils.security import hash_password, check_password
from datetime import datetime, timedelta

auth_bp = Blueprint("auth", __name__)

MAX_FAILED_ATTEMPTS = 5
LOCK_TIME = 5  # minuty


@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json()

    username = data.get("username")
    email = data.get("email")
    password = data.get("password")

    if not username or not email or not password:
        return jsonify({"error": "Missing data"}), 400

    # sprawdzenie czy user istnieje
    if User.query.filter((User.username == username) | (User.email == email)).first():
        return jsonify({"error": "User already exists"}), 400

    user = User(
        username=username,
        email=email,
        password_hash=hash_password(password),
        role=UserRole.USER
    )

    db.session.add(user)
    db.session.commit()

    return jsonify({"message": "User created"}), 201


@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    username = data.get("username")
    password = data.get("password")

    user = User.query.filter_by(username=username).first()

    if not user:
        return jsonify({"error": "Invalid credentials"}), 401

    # 🔒 blokada brute force
    if user.failed_logins >= MAX_FAILED_ATTEMPTS:
        if user.last_failed_login and datetime.utcnow() - user.last_failed_login < timedelta(minutes=LOCK_TIME):
            return jsonify({"error": "Account temporarily locked"}), 403
        else:
            user.failed_logins = 0

    if not check_password(password, user.password_hash):
        user.failed_logins += 1
        user.last_failed_login = datetime.utcnow()
        db.session.commit()
        return jsonify({"error": "Invalid credentials"}), 401

    # reset po poprawnym logowaniu
    user.failed_logins = 0
    db.session.commit()

    return jsonify({
        "message": "Logged in",
        "role": user.role
    })