class MovementEngine:
    DIRECTIONS = ("NORTH", "EAST", "SOUTH", "WEST")
    DELTAS = {"NORTH": (0, 1), "EAST": (1, 0), "SOUTH": (0, -1), "WEST": (-1, 0)}

    def turn_left(self, direction):
        return self.DIRECTIONS[(self.DIRECTIONS.index(direction) - 1) % 4]

    def turn_right(self, direction):
        return self.DIRECTIONS[(self.DIRECTIONS.index(direction) + 1) % 4]

    def next_position(self, x, y, direction):
        dx, dy = self.DELTAS[direction]
        return x + dx, y + dy
