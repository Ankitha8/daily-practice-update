#Inheritance is an OOP concept in which a child class acquires the properties and methods of a parent class.
#Main advantages:Code reusability,Less duplicate code,Easy maintenanceExtend existing functionality,Represents an IS-A relationship.
#Parent class:Class whose features are inherited
#Child class:Class that inherits features
#Base class:Another name for parent
#Derived class:Another name for child
#Inheritance:Acquiring parent functionality
#syntax:
class Parent:
    def display(self):
        print("Parent class")
class Child(Parent):
    pass
obj = Child()
obj.display()
#Even though display() is not written inside Child, the child object can access it because of inheritance.
class Person:
    def details(self):
        print("I am a person")
class Student(Person):
    pass
obj = Student()
obj.details()
#Single inheritance means one child class inherits from exactly one parent class.
#we use it so a child class can reuse code and extend features from one parent class without duplicating logic
#One parent and one child.
#Parent name goes inside child-class parentheses.
#Child can access parent methods.
#Child can create its own methods.
#Use pass when no additional implementation is needed.
#Child constructor doesn't automatically call parent constructor if it defines its own.
#the child inherit's the parent constructor If the child doesn't define its own __init__(), it can use the parent's constructor.
#child can Inherit and access the parent's methods.
#If the child has its own constructor The child's constructor is used instead,The parent constructor won't run automatically.
#A child can have its own methods and attributes in addition to inherited functionality.
class Employee:
    def work(self):
        print("Employee is working")
class Developer(Employee):
    def coding(self):
        print("Developer is coding")
dev = Developer()
dev.work()    # Parent method
dev.coding()  # Child method