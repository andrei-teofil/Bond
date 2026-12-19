from flask import Blueprint, jsonify, request
from repositories import user_repo

users_bp = Blueprint("users", __name__)

# HTTP METHODS:
# GET = primesc date
# POST = creez date noi
# PUT = inlocuiesc date (total) cu alte date
# PATCH = actualizez (partial) date
# DELETE = sterg date
@users_bp.route("", methods=["GET"])
def get_users():
    users = user_repo.get_users()
    return jsonify(users), 200

@users_bp.route("/<int:id>", methods=["GET"])
def get_user(id):
    user = user_repo.get_user_by_id(id)
    
    if user is None:
        return jsonify({"error" : "User not found"}), 404

    return jsonify(user), 200

@users_bp.route("", methods=["POST"])
def add_user():
    data = request.get_json()

    if (
        not data
        or "username" not in data 
        or "first_name" not in data
        or "last_name" not in data\
        or "date_of_birth" not in data 
        or "email" not in data
        or "password" not in data
    ):
        return jsonify({"error": "Missing attributes"}), 400

    newUser = user_repo.add_user(
        data["username"],
        data["first_name"],
        data["last_name"],
        data["date_of_birth"],
        data["email"],
        data["password"],
    )

    return jsonify(newUser), 201

@users_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    if (
        not data
        or "username" not in data 
        or "password" not in data
    ):
        return jsonify({"error": "Missing attributes"}), 400

    loggedInUser = user_repo.login(
        data["username"],
        data["password"],
    )

    if not loggedInUser:
        return jsonify({"error": "Invalid username or password"}), 401

    return jsonify(loggedInUser), 200

