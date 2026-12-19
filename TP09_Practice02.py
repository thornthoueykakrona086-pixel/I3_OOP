
class Product:

    def __init__(self, name, price, product_id):
        self.name = name
        self.price = price
        self.product_id = product_id


class Customer:

    def __init__(self, name, email):
        self.name = name
        self.email = email


class ShoppingCart:

    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)
        print(product.name, "added to cart")

    def remove_product(self, product):
        if product in self.products:
            self.products.remove(product)
            print(product.name, "removed from cart")
        else:
            print("Product not found")

    def calculate_total(self):
        return sum(product.price for product in self.products)


class Order:

    def __init__(self, customer, cart):
        self.customer = customer
        self.products = cart.products.copy()
        self.total = sum(
            product.price for product in self.products
        )

    def display_order(self):
        print("Customer:", self.customer.name)
        print("Email:", self.customer.email)

        print("Order Details:")

        for product in self.products:
            print(product.name, "-", product.price)

        print("Total Price:", self.total)


# Create products
p1 = Product("Laptop", 800, "P001")
p2 = Product("Mouse", 20, "P002")
p3 = Product("Keyboard", 30, "P003")

# Create customer
customer = Customer("Dara", "dara@gmail.com")

# Create shopping cart
cart = ShoppingCart()

# Add products
cart.add_product(p1)
cart.add_product(p2)
cart.add_product(p3)

# Calculate total
print("Cart Total:", cart.calculate_total())

# Create order
order = Order(customer, cart)

# Display order
order.display_order()
