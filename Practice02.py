
# Parent class
class Device:
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price

    def device_info(self):
        print("Brand :", self.brand)
        print("Price :", self.price)


# Child class
class Computer(Device):
    def __init__(self, brand, price, processor, ram):
        super().__init__(brand, price)
        self.processor = processor
        self.ram = ram

    def device_info(self):
        super().device_info()
        print("Processor :", self.processor)
        print("RAM :", self.ram)


# Grandchild class
class Laptop(Computer):
    def __init__(self, brand, price, processor, ram,
                 battery, weight):
        super().__init__(brand, price, processor, ram)
        self.battery = battery
        self.weight = weight

    def device_info(self):
        super().device_info()
        print("Battery :", self.battery)
        print("Weight :", self.weight)


laptop = Laptop(
    "Dell",
    1200,
    "Intel Core i7",
    "16 GB",
    "8 Hours",
    "2 KG"
)

laptop.device_info()
