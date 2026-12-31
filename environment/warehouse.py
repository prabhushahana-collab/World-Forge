class Warehouse:
    def __init__(self, width=10, height=10, obstacles=None, objects=None):
        if width <= 0 or height <= 0:
            raise ValueError("Warehouse dimensions must be positive.")
        self.width, self.height = width, height
        self.obstacles = {tuple(p) for p in (obstacles or [])}
        self.objects = {}
        for item in (objects or []):
            obj = dict(item)
            obj["position"] = tuple(obj["position"])
            self.objects[obj["id"]] = obj
        self.validate_layout()

    def validate_layout(self):
        for point in self.obstacles:
            if not self.in_bounds(*point):
                raise ValueError(f"Obstacle outside warehouse: {point}")
        for obj in self.objects.values():
            point = obj["position"]
            if not self.in_bounds(*point) or point in self.obstacles:
                raise ValueError(f"Invalid object position: {point}")

    def in_bounds(self, x, y):
        return 0 <= x < self.width and 0 <= y < self.height

    def is_blocked(self, x, y):
        return (x, y) in self.obstacles

    def object_at(self, x, y):
        for obj in self.objects.values():
            if obj["position"] == (x, y):
                return obj
        return None

    def to_dict(self):
        return {
            "width": self.width,
            "height": self.height,
            "coordinate_system": "origin at southwest; x increases east; y increases north",
            "obstacles": [{"x": x, "y": y} for x, y in sorted(self.obstacles)],
            "objects": [
                {"id": o["id"], "category": o["category"],
                 "position": {"x": o["position"][0], "y": o["position"][1]}}
                for o in self.objects.values()
            ],
        }
