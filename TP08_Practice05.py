
class Vector2D:

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"({self.x}, {self.y})"

    def __add__(self, other):
        return Vector2D(
            self.x + other.x,
            self.y + other.y
        )

    def __sub__(self, other):
        return Vector2D(
            self.x - other.x,
            self.y - other.y
        )

    def __mul__(self, scalar):
        return Vector2D(
            self.x * scalar,
            self.y * scalar
        )


# Create objects
v1 = Vector2D(2, 3)
v2 = Vector2D(4, 5)

# Addition
print("Addition:", v1 + v2)

# Subtraction
print("Subtraction:", v1 - v2)

# Multiplication
print("Multiplication:", v1 * 2)
