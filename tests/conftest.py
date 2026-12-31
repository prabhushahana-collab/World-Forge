import pytest
from app import create_app
from simulation.simulation_engine import SimulationEngine

@pytest.fixture
def simulation():
    return SimulationEngine(width=5, height=5, initial_position=(0, 0),
        obstacles=[(0, 1)], objects=[{"id": "box-1", "category": "box", "position": (1, 0)}])

@pytest.fixture
def client(simulation):
    app = create_app(simulation=simulation)
    app.config["TESTING"] = True
    return app.test_client()
