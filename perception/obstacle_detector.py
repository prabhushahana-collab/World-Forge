class ObstacleDetector:
    """Normalizes obstacle coordinates supplied by a map or perception model."""
    def normalize_obstacles(self, coordinates):
        result = set()
        for point in coordinates:
            if len(point) != 2:
                raise ValueError("Each obstacle coordinate must contain x and y.")
            result.add((int(point[0]), int(point[1])))
        return result
