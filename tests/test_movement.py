def test_forward_and_obstacle_block(simulation):
    # North is blocked at (0, 1).
    result = simulation.execute("MOVE_FORWARD")
    assert result["success"] is False
    assert simulation.snapshot()["robot"]["position"] == {"x": 0, "y": 0}

def test_move_east(simulation):
    simulation.execute("TURN_RIGHT")
    result = simulation.execute("MOVE_FORWARD")
    assert result["success"] is True
    assert result["state"]["position"] == {"x": 1, "y": 0}
