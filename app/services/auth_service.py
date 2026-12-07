import os
import jwt
from functools import wraps
from flask import request, jsonify, g
from ..models import Recipe
from werkzeug.security import check_password_hash
from datetime import datetime, timedelta
from flask import current_app

JWT_SECRET = os.getenv("JWT_SECRET")

def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        auth_header = request.headers.get("Authorization", "")

        if not auth_header.startswith("Bearer "):
            return jsonify({"error": "Missing or invalid token"}), 401

        token = auth_header[len("Bearer "):]

        try:
            payload = jwt.decode(
                token,
                JWT_SECRET,
                algorithms=["HS256"]
            )
            user_id = payload["sub"]
        except jwt.ExpiredSignatureError:
            return jsonify({"error": "Token expired"}), 401
        except jwt.InvalidTokenError:
            return jsonify({"error": "Invalid token"}), 401

        g.user_id = int(user_id)
        print("Authenticated user ID:", g.user_id)
        g.role = payload.get("role", "user")

        return f(*args, **kwargs)

    return decorated

def owner_or_admin_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        recipe_id = kwargs["recipe_id"]

        recipe = Recipe.query.filter_by(id=recipe_id).first()

        if recipe is None:
            return jsonify({"error": "Recipe not found"}), 404

        if g.role != "admin" and g.user_id != recipe.owner_id:
            return jsonify({"error": "Forbidden: not your recipe"}), 403

        return f(*args, **kwargs)

    return decorated

def authenticate_user(user, password):
    if user is None:
        return None

    if not check_password_hash(user.password_hash, password):
        return None

    payload = {
        "sub": str(user.id),
        "role": user.role,
        "exp": datetime.utcnow() + timedelta(hours=1),
    }

    token = jwt.encode(
        payload,
        current_app.config["SECRET_KEY"],
        algorithm="HS256"
    )

    return {
        "id": user.id,
        "username": user.username,
        "token": token
    }