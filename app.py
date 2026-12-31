from flask import Flask, jsonify
from flask_cors import CORS
from config import Config
from simulation.simulation_engine import SimulationEngine
from routes.robot_routes import robot_bp
from routes.simulation_routes import simulation_bp

def create_app(config_object=Config, simulation=None):
    app = Flask(__name__)
    app.config.from_object(config_object)
    CORS(app)
    app.extensions["simulation"] = simulation or SimulationEngine(
        width=app.config["GRID_WIDTH"],
        height=app.config["GRID_HEIGHT"],
        initial_position=app.config["INITIAL_POSITION"],
        initial_direction=app.config["INITIAL_DIRECTION"],
        obstacles=app.config["DEFAULT_OBSTACLES"],
        objects=app.config["DEFAULT_OBJECTS"],
    )
    app.register_blueprint(robot_bp, url_prefix="/api/robot")
    app.register_blueprint(simulation_bp, url_prefix="/api/simulation")

    @app.get("/api/environment")
    def environment_status():
        snapshot = app.extensions["simulation"].snapshot()
        return jsonify({"success": True, **snapshot["environment"]})

    @app.get("/api/health")
    def health():
        return jsonify({"success": True, "status": "healthy",
                        "application": "World Forge AI - Module 3"})

    @app.errorhandler(404)
    def not_found(_error):
        return jsonify({"success": False, "error": "Endpoint not found."}), 404

    @app.errorhandler(500)
    def server_error(_error):
        return jsonify({"success": False, "error": "Internal server error."}), 500

    return app

app = create_app()

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=app.config["DEBUG"])
