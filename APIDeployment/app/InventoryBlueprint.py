from flask import Blueprint, request, jsonify

inventory_bp = Blueprint("inventory", __name__)

inventory = []

@inventory_bp.route("/", methods=["GET"])
def get_inventory():
    return jsonify(inventory)

@inventory_bp.route("/", methods=["POST"])
def add_inventory():
    data = request.json
    inventory.append(data)
    return jsonify(data), 201