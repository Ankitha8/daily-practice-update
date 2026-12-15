#Multilevel Inheritance
#One class inherits from another child class, forming a chain.
class Grandparent:
    def house(self):
        print("Grandparent owns a house")
class Parent(Grandparent):
    def car(self):
        print("Parent owns a car")
class Child(Parent):
    def bike(self):
        print("Child owns a bike")
obj = Child()
obj.house()
obj.car()
obj.bike()
#The Child can access methods from both Parent and Grandparent.
class Animal:
    def eat(self):
        print("eats food")
class Dog(Animal):
    def bark(self):
        print("barks")
class Puppy(Dog):
    def play(self):
        print("plays")
obj = Puppy()
obj.eat()
obj.bark()
obj.play()