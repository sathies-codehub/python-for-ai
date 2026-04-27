class Animal:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed
    
    def eat(self):
        print("Eating")
    
    def sleep(self):
        print("Sleeping")
    
    def sound(self):
        print("makes a soung")


class Dog(Animal):
    def __init__(self, name, breed, color):
        super().__init__(name, breed)
        self.color = color

    def run(self):
        print(f"{self.name} is running!!")
    
    def sound(self):
        print("Wuve Wuve")

class Cat(Animal):
    def sound(self):
        print("Meow Meow")


dog1 = Dog("Naava", "Naaty", "Light Brown")
dog1.eat()
dog1.sleep()
dog1.sound()
print(dog1.name)
print(dog1.breed)
print(dog1.color)
print("=============")
cat = Cat("Meena", "Native");
cat.sound()
print(cat.name)
print(cat.breed)