#Abstraction means hiding internal implementation details and showing only the necessary features to the user.
#Python supports abstraction using the abc module.
from abc import ABC, abstractmethod
class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass
class Car(Vehicle):
    def start(self):
        print("Car started")
c = Car()
c.start()
#- ABC → Abstract Base Class.
# @abstractmethod → Defines a method that child classes must implement.
# Abstract classes cannot be instantiated while they have unimplemented abstract methods.
# Child classes provide the implementation.
from abc import ABC, abstractmethod
class Shape(ABC):
    def display(self):
        print("Shape")
    @abstractmethod
    def area(self):
        pass
class Circle(Shape):
    pass
c = Circle()
#Raises TypeError.
#because Circle has not implemented the abstract method area() inherited from Shape.
#To fix it, we must implement area() inside Circle.