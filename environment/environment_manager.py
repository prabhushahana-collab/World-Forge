class EnvironmentManager:
    def __init__(self, warehouse):
        self.warehouse = warehouse

    def can_enter(self, x, y):
        if not self.warehouse.in_bounds(x, y):
            return False, "Movement blocked: target is outside warehouse boundaries."
        if self.warehouse.is_blocked(x, y):
            return False, "Movement blocked: obstacle detected at target position."
        return True, None

    def pick_object(self, x, y):
        obj = self.warehouse.object_at(x, y)
        if obj is None:
            return None
        return self.warehouse.objects.pop(obj["id"])

    def drop_object(self, obj, x, y):
        if not self.warehouse.in_bounds(x, y) or self.warehouse.is_blocked(x, y):
            return False
        if self.warehouse.object_at(x, y) is not None:
            return False
        obj["position"] = (x, y)
        self.warehouse.objects[obj["id"]] = obj
        return True
