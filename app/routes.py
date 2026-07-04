from flask import Blueprint, jsonify, request

from app import store
from app.validators import is_valid_kenyan_plate

bp = Blueprint("api", __name__)


@bp.route("/vehicles", methods=["POST"])
def create_vehicle():
    data = request.get_json(silent=True)
    if not data or "plate" not in data:
        return jsonify({"error": "plate is required"}), 400

    if not is_valid_kenyan_plate(data["plate"]):
        return jsonify({"error": "invalid plate format"}), 400

    if store.get_vehicle(data["plate"]):
        return jsonify({"error": "vehicle already exists"}), 409

    vehicle = store.add_vehicle(data["plate"], data.get("owner"))
    return jsonify(vehicle), 201


@bp.route("/vehicles/<plate>", methods=["GET"])
def get_vehicle(plate):
    vehicle = store.get_vehicle(plate)
    if not vehicle:
        return jsonify({"error": "Vehicle not found"}), 404
    return jsonify(vehicle), 200


@bp.route("/vehicles/<plate>", methods=["DELETE"])
def delete_vehicle(plate):
    vehicle = store.delete_vehicle(plate)
    if not vehicle:
        return jsonify({"error": "Vehicle not found"}), 404
    return "", 204
