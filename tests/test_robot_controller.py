def test_robot_initial_state(simulation):
    state = simulation.snapshot()["robot"]
    assert state["position"] == {"x": 0, "y": 0}
    assert state["direction"] == "NORTH"

def test_turn_left_and_right(simulation):
    assert simulation.execute("TURN_LEFT")["state"]["direction"] == "WEST"
    assert simulation.execute("TURN_RIGHT")["state"]["direction"] == "NORTH"

def test_invalid_action(simulation):
    result = simulation.execute("FLY")
    assert result["success"] is False
