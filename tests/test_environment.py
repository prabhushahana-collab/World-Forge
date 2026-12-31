def test_pick_and_drop_object(simulation):
    simulation.execute("TURN_RIGHT")
    simulation.execute("MOVE_FORWARD")
    picked = simulation.execute("PICK_OBJECT")
    assert picked["success"] is True
    assert picked["state"]["carrying"] == "box-1"
    dropped = simulation.execute("DROP_OBJECT")
    assert dropped["success"] is True
    assert dropped["state"]["carrying"] is None
