
class Rectangle:
    def __init__(self, length, width):
        self.__length = 0
        self.__width = 0

        self.set_length(length)
        self.set_width(width)

    # Getters
    def get_length(self):
        return self.__length

    def get_width(self):
        return self.__width

    # Setters
    def set_length(self, length):
        if length <= 0:
            raise ValueError("Length must be positive")
        self.__length = length

    def set_width(self, width):
        if width <= 0:
            raise ValueError("Width must be positive")
        self.__width = width

    # Calculate area
    def area(self):
        return self.__length * self.__width

    # Calculate perimeter
    def perimeter(self):
        return 2 * (self.__length + self.__width)

    def __str__(self):
        return (
            f"Length : {self.__length}\n"
            f"Width : {self.__width}\n"
            f"Area : {self.area()}\n"
            f"Perimeter : {self.perimeter()}"
        )


r = Rectangle(10, 5)

print(r)
