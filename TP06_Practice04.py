
class MobilePhone:
    def __init__(self, brand, model, battery):
        self.__brand = brand
        self.__model = model

        if battery < 0 or battery > 100:
            raise ValueError("Battery must be between 0 and 100")

        self.__battery = battery

    # Getters
    def get_brand(self):
        return self.__brand

    def get_model(self):
        return self.__model

    def get_battery(self):
        return self.__battery

    # Charge battery
    def charge(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")

        if self.__battery + amount > 100:
            raise ValueError("Battery cannot exceed 100%")

        self.__battery += amount

    # Use battery
    def use_battery(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")

        if amount > self.__battery:
            raise ValueError("Not enough battery")

        self.__battery -= amount

    def __str__(self):
        return (
            f"Brand : {self.__brand}\n"
            f"Model : {self.__model}\n"
            f"Battery : {self.__battery}%"
        )


phone = MobilePhone("Samsung", "Galaxy S24", 80)

print(phone)

phone.charge(10)

print("\nCharging : 10%")
print("New Battery :", phone.get_battery(), "%")

# Test battery usage
phone.use_battery(20)
print("After using battery:", phone.get_battery(), "%")
