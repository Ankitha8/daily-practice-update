#Method Overriding
#Method overriding is Defining the same method in the parent and child class with a different implementation.
#When a child class creates a method with the same name as the parent class method, it is called method overriding.
#used To change the parent's method behaviour in the child class.
class Animal:
    def sound(self):
        print("Animal makes sound")
class Dog(Animal):
    def sound(self):
        print("Dog barks")
d = Dog()
d.sound()
#Animal is the parent class,Dog is the child class,Both have a method called sound().
#Child's method overrides the parent's method.
#super() is used to access parent class methods and constructors from the child class.
#it is used To reuse parent class functionality without writing it again.
#class Animal:
#   def sound(self):
#       print("Animal makes sound")
#class Dog(Animal):
#   def sound(self):
#        super().sound()
#        print("Dog barks")
#d = Dog()
#d.sound()
#super().sound() calls the parent method,print("Dog barks") executes the child method.
#super() does not always mean directly calling the parent. It follows the Method Resolution Order (MRO).
#MRO (Method Resolution Order):
#MRO decides the order in which Python searches for methods in inheritance.