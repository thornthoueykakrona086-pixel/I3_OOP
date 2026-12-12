
class Product:
    def __init__(self, name, price, quantity):
        if price < 0 or quantity < 0:
            raise ValueError("Price and quantity cannot be negative")

        self.__name = name
        self.__price = price
        self.__quantity = quantity

    def get_name(self):
        return self.__name

    def get_price(self):
        return self.__price

    def get_quantity(self):
        return self.__quantity

    def add_stock(self, quantity):
        if quantity <= 0:
            raise ValueError("Quantity must be positive")

        self.__quantity += quantity

    def remove_stock(self, quantity):
        if quantity <= 0:
            raise ValueError("Quantity must be positive")

        if quantity > self.__quantity:
            raise ValueError("Not enough stock")

        self.__quantity -= quantity

    def total_value(self):
        return self.__price * self.__quantity

    def display_info(self):
        print("Product :", self.__name)
        print("Price :", self.__price)
        print("Quantity :", self.__quantity)
        print("Total Inventory Value :", self.total_value())


# Create products
p1 = Product("Laptop", 800, 5)
p2 = Product("Mouse", 20, 10)
p3 = Product("Keyboard", 50, 8)

p1.display_info()

# Test stock operations
p1.add_stock(2)
print("\nAfter adding stock:")
p1.display_info()

p1.remove_stock(2)
print("\nAfter removing stock:")
p1.display_info()
