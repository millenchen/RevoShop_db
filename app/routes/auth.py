from flask import Blueprint, request, jsonify
from app import db
from app.models.user import User
from werkzeug.security import generate_password_hash
import uuid

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json()

    if not data or not data.get("username") or not data.get("email") or not data.get("password"):
        return jsonify({"error": "username, email, and password are required"}), 400

    if User.query.filter_by(email=data["email"]).first():
        return jsonify({"error": "Email already registered"}), 409

    user = User(
        username=data["username"],
        email=data["email"],
        password_hash=generate_password_hash(data["password"], method="pbkdf2:sha256")
    )
    db.session.add(user)
    db.session.commit()

    return jsonify({
        "id":       str(user.id),
        "username": user.username,
        "email":    user.email
    }), 201

@auth_bp.route("/users/<uuid:user_id>", methods=["GET"])
def get_user(user_id):
    user = db.session.get(User, user_id)
    if user is None:
        return jsonify({"error": "User not found"}), 404
    return jsonify({
        "id":         str(user.id),
        "username":   user.username,
        "email":      user.email,
        "created_at": user.created_at.isoformat() if user.created_at else None
    })
