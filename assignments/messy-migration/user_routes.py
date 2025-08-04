from flask import Blueprint, request, jsonify
from models import *
from utils import hash_password, check_password

users_bp = Blueprint("users", __name__)

@users_bp.route("/", methods=["GET"])
def home():
    return jsonify({"message": "User Management System running"}), 200

@users_bp.route("/users", methods=["GET"])
def get_all_users():
    users = fetch_all_users()
    return jsonify([dict(u) for u in users])

@users_bp.route("/user/<int:user_id>", methods=["GET"])
def get_user(user_id):
    user = fetch_user_by_id(user_id)
    if user:
        return jsonify(dict(user))
    return jsonify({"error": "User not found"}), 404

@users_bp.route("/users", methods=["POST"])
def create_user():
    data = request.get_json()
    try:
        insert_user(data["name"], data["email"], hash_password(data["password"]))
        return jsonify({"message": "User created"}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@users_bp.route("/user/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    data = request.get_json()
    if "name" not in data or "email" not in data:
        return jsonify({"error": "Name and email required"}), 400
    update_user_by_id(user_id, data["name"], data["email"])
    return jsonify({"message": "User updated"})

@users_bp.route("/user/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    delete_user_by_id(user_id)
    return jsonify({"message": "User deleted"})

@users_bp.route("/search", methods=["GET"])
def search_users():
    name = request.args.get("name")
    if not name:
        return jsonify({"error": "Name parameter is required"}), 400
    users = search_users_by_name(name)
    return jsonify([dict(u) for u in users])

@users_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")
    user = fetch_user_by_email_and_password(email, hash_password(password))
    if user:
        return jsonify({"status": "success", "user_id": user["id"]})
    return jsonify({"status": "failed"}), 401
