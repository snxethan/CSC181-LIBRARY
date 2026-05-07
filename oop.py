class Pet:
    def __init__(self, name, age, species):
        self.name = name
        self.age = age
        self.species = species

    def speak(self):
        return "I am a pet!"

    def can_climb(self):
        return False

    def __str__(self):
        return f"{self.name} is a {self.age}-year-old {self.species}."
   
class Dog(Pet):
    def __init__(self, name, age, breed):
        super().__init__(name, age, "dog")
        self.breed = breed

    def speak(self):
        return "Woof!"
   

class Cat(Pet):
    def __init__(self,name,age,hair):
        super().__init__(name, age, "cat")
        self.hair = hair

    def speak(self):
        return "Meow!"
   
class Snail(Pet):
    def __init__(self,name,age,color):
        super().__init__(name, age, "snail")
        self.color = color

    def speak(self):
        return "Slurp!"
   
    def can_climb(self):
        return True

class Bird(Pet):
    def __init__(self, name, age, wing_color):
        super().__init__(name, age, "bird")
        self.wing_color = wing_color

    def speak(self):
        return "Chirp!"

    def can_fly(self):
        return True
   
# Create Pet objects
pet1 = Pet("Fluffy", 3, "cat")
pet2 = Pet("Buddy", 5, "dog")
pet3 = Snail("Gary", 2, "snail")
pet4 = Bird("Tweety", 1, "yellow")

print(pet1)
print(pet1.speak())
print(pet2)
print(pet2.speak())
print(pet3)
print(pet3.speak())
if(pet3.can_climb()):
    print("I can climb!")
print(pet4)
print(pet4.speak())
if pet4.can_fly():
    print("I can fly!")