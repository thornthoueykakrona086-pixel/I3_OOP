
import math


# Parent class
class Shape:
    def area(self):
        return 0


# Child class 1
class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


# Child class 2
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2


# Child class 3
class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height


# Create objects
rectangle = Rectangle(10, 5)
circle = Circle(5)
triangle = Triangle(8, 6)

# Display areas
print("Rectangle Area :", rectangle.area())
print("Circle Area :", round(circle.area(), 2))
print("Triangle Area :", triangle.area())
