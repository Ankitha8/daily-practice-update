#Hierarchical Inheritance
#Multiple child classes inherit from the same parent class.
class Animal:
    def eat(self):
        print("Animals eat food")
class Dog(Animal):
    def bark(self):
        print("Dog barks")
class Cat(Animal):
    def meow(self):
        print("Cat meows")
d = Dog()
c = Cat()
d.eat()
d.bark()
c.eat()
c.meow()

class Vehicle:
    def start(self):
        print("Vehicle starts")
class Car(Vehicle):
    def drive(self):
         print("Car drives")
class Bike(Vehicle):
    def ride(self):
        print("Bike rides")
c = Car()
b = Bike()
c.drive()
c.start()
b.ride()
b.start()