# name mangling:Python changes the name of a private attribute by adding the class name before it.
class Employee:
    def __init__(self):
        self.__bonus = 5000
e = Employee()
print(e._Employee__bonus) #5000
#__bonus is the private attribute,Python internally changes it to _Employee__bonus.
#This is called name mangling,It does not make the attribute completely inaccessible; it helps avoid accidental access.

#Getter and Setter Methods:
#Getter: Used to read a private attribute.
#Setter: Used to update a private attribute.
#Getter reads private data.
#Setter modifies private data.
#Setters can validate data before updating it.
#They help implement encapsulation.
class Bank:
    def __init__(self):
        self.__balance = 10000
    def get_balance(self):  # Getter
        return self.__balance
    def set_balance(self, amount):  # Setter
        if amount > 0:
            self.__balance = amount
        else:
            print("Invalid amount")
b = Bank()
print(b.get_balance())
b.set_balance(20000) 
print(b.get_balance())

class Student:
    def __init__(self):
        self.__marks = 50
    def set_marks(self, marks):
        if marks >= 0 and marks <= 100:
            self.__marks = marks

    def get_marks(self):
        return self.__marks
s = Student()
s.set_marks(90)
print(s.get_marks())
s.set_marks(150)
print(s.get_marks())
#First, marks become 90.Then 150 is rejected because it is outside the valid range.Previous value 90 remains unchanged.

#Property Decorator (@property):
#The @property decorator allows us to access a method like an attribute.It is commonly used for getters and setters.
class Student:
    def __init__(self):
        self.__marks = 50
    @property
    def marks(self):
        return self.__marks
    @marks.setter
    def marks(self, value):
        if 0 <= value <= 100:
            self.__marks = value
s = Student()
print(s.marks)
s.marks = 90
print(s.marks)
#@property → getter
#@marks.setter → setter.
#We access s.marks, not s.marks().
#It provides controlled access to attributes.