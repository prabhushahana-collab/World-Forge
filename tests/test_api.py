def test_health(client):
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.get_json()["status"] == "healthy"

def test_start_and_status(client):
    assert client.post("/api/simulation/start").status_code == 200
    assert client.get("/api/robot/status").status_code == 200

def test_action_validation(client):
    response = client.post("/api/robot/action", json={})
    assert response.status_code == 400

def test_action_endpoint(client):
    response = client.post("/api/robot/action", json={"action": "TURN_RIGHT"})
    assert response.status_code == 200
    assert response.get_json()["success"] is True

def test_reset(client):
    response = client.post("/api/simulation/reset")
    assert response.status_code == 200
