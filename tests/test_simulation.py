def test_reset_restores_initial_state(simulation):
    simulation.execute("TURN_RIGHT")
    simulation.execute("MOVE_FORWARD")
    result = simulation.reset()
    assert result["robot"]["position"] == {"x": 0, "y": 0}
    assert result["robot"]["direction"] == "NORTH"
    assert result["robot"]["action_history"] == []
