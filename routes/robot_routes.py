from flask import Blueprint, current_app, jsonify, request

robot_bp = Blueprint("robot", __name__)

@robot_bp.post("/action")
def robot_action():
    data = request.get_json(silent=True)
    if not isinstance(data, dict) or "action" not in data:
        return jsonify({"success": False, "error": "JSON body with 'action' is required."}), 400
    result = current_app.extensions["simulation"].execute(data["action"])
    return jsonify(result), (200 if result["success"] else 400)

@robot_bp.get("/status")
def robot_status():
    return jsonify({"success": True, **current_app.extensions["simulation"].snapshot()["robot"]})
