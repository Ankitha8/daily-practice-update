#Public attributes:Can be accessed from anywhere,No underscore is used.
class Student:
    def __init__(self):
        self.name = "Anu"
s = Student()
print(s.name)  # Anu

#Protected attributes:Written using a single underscore _,Meant to be used inside the class and its child classes.Python does not strictly prevent outside access.
class Student:
    def __init__(self):
        self._marks = 90
s = Student()
print(s._marks)  # 90

#. Private attributes:Written using double underscores __,Cannot be accessed directly using the normal attribute name from outside the class,Python uses name mangling
class Student:
    def __init__(self):
        self.__marks = 90
s = Student()
# print(s.__marks)  # AttributeError

#eg:
class Employee:
    def __init__(self):
        self.name = "Anu"
        self._salary = 30000
        self.__bonus = 5000
e = Employee()
print(e.name) #Anu
print(e._salary) #30000
print(e.__bonus) #AttributeError: 'Employee' object has no attribute '__bonus'
