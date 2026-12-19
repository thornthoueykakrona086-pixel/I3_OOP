
class Animal:

    def sound(self):
        return "Animal sound"


class Dog(Animal):

    def sound(self):
        return "Woof woof"


class Cat(Animal):

    def sound(self):
        return "Meow meow"


class Cow(Animal):

    def sound(self):
        return "Moo moo"


class Duck(Animal):

    def sound(self):
        return "Quack quack"


class Lion(Animal):

    def sound(self):
        return "Roar"


# Function
def make_sound(animal):
    print(animal.sound())


# Create objects
animals = [
    Dog(),
    Cat(),
    Cow(),
    Duck(),
    Lion()
]

# Loop
for animal in animals:
    make_sound(animal)
