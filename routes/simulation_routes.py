from flask import Blueprint, current_app, jsonify

simulation_bp = Blueprint("simulation", __name__)

@simulation_bp.post("/start")
def start_simulation():
    return jsonify(current_app.extensions["simulation"].start()), 200

@simulation_bp.get("/environment")
def get_environment():
    snapshot = current_app.extensions["simulation"].snapshot()
    return jsonify({"success": True, **snapshot["environment"]}), 200

@simulation_bp.post("/reset")
def reset_simulation():
    return jsonify(current_app.extensions["simulation"].reset()), 200
