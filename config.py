class Config:
    SECRET_KEY = "change-this-in-production"
    GRID_WIDTH = 10
    GRID_HEIGHT = 10
    INITIAL_POSITION = (0, 0)
    INITIAL_DIRECTION = "NORTH"
    # Coordinates use (x, y): x increases east, y increases north.
    DEFAULT_OBSTACLES = [(3, 0), (3, 1), (5, 4)]
    DEFAULT_OBJECTS = [
        {"id": "box-1", "category": "box", "position": (2, 0)},
        {"id": "pallet-1", "category": "pallet", "position": (6, 2)},
    ]
