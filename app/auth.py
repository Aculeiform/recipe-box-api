from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash
from .services.auth_service import authenticate_user
from .models import User
from .extensions import db, limiter
from sqlalchemy.exc import IntegrityError

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login", methods=["POST"])
@limiter.limit("5 per minute")
def login():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid credentials"}), 400

    username = data.get("username")
    password = data.get("password")

    if not isinstance(username, str) or not username.strip():
        return jsonify({"error": "Username is required"}), 400

    if not isinstance(password, str) or not password:
        return jsonify({"error": "Password is required"}), 400

    user = User.query.filter_by(username=username.strip()).first()
    result = authenticate_user(user, password)

    if result is None:
        return jsonify({"error": "Invalid credentials"}), 401

    return jsonify(result), 200

@auth_bp.route("/register", methods=["POST"])
@limiter.limit("5 per minute")
def register():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return {"error": "Registration data is required"}, 400

    username = data.get("username")
    password = data.get("password")
    email = data.get("email")

    if not all(
        isinstance(value, str) and value.strip()
        for value in (username, password, email)
    ):
        return {
            "error": "username, password, and email are required and cannot be blank"
        }, 400

    username = username.strip()
    email = email.strip()

    password_hash = generate_password_hash(password)

    try:
        user = User(
            username=username,
            email=email,
            password_hash=password_hash
        )

        db.session.add(user)
        db.session.commit()

    except IntegrityError:
        db.session.rollback()
        return {"error": "Username or email already exists"}, 409

    return {
        "message": "User registered successfully",
        "user_id": user.id
    }, 201