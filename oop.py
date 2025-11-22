# Задание 1
# Инкапсуляция

class Person:
    def __init__(self):
        self.age = None
    def identify(self, age):
        if age <= 0:
            raise Exception('Внимание ошибка. Возрост не может быть отрицательным!')
        self.age = age

    def get_age(self):
        return self.age

p = Person()
p.identify(25)
print(p.get_age())

p.identify(-5)



# Задание 2.
# Наследование

class Animal:
    def __init__(self, name):
        self.name = name
    def speak(self):
        return "I am an animal"
class Dog(Animal):
    def speak(self):
        return 'Woof'
class Cat(Animal):
    def speak(self):
        return 'Meow'

dog = Dog('Белка')
cat = Cat('Барс')
print(dog.name, dog.speak())
print(cat.name, cat.speak())



# Задание 3.
# Полиморфизм

class Vehicle:
    def move(self):
        return "Vehicle is moving"
class Car(Vehicle):
    def move(self):
        return "Car is moving"
class Bicycle(Vehicle):
    def move(self):
        return "Bicycle is moving"
def move(vehicle):
    return vehicle.move()

print(move(Car()))
print(move(Bicycle()))



# Задание 4.
# Абстракция

from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self):
       pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
        self.pi = 3.14

    def area(self):
        return self.radius * self.pi ** 2.7
rect = Rectangle(10, 5)
circle = Circle(7)

print(rect.area())  # Вывод: 50
print(circle.area())