#Updating object attributes directly
#Updating an attribute means changing the existing value of an object's variable.
#For example: Ravi's salary is ₹30,000.
#Later, his salary increases to ₹50,000.
#We need to update the salary without creating a new object. Python allows us to do this directly.
#syntax: object_name.attribute_name = new_value
#eg: e1.salary = 50000 (e1 → object name, salary → attribute name,50000 → new value.)
class Employee: # Creating a class
    # Constructor
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
# Creating an object
e1 = Employee("Ravi", 30000)
# Displaying original salary
print("Old salary:", e1.salary)
# Updating salary directly
e1.salary = 50000
# Displaying updated salary
print("New salary:", e1.salary)

class Student:
    def __init__(self,name,marks):
      self.name = name
      self.marks = marks
s1 = Student("Ravi",85)
s2 = Student("Asha",90)
print("ravi's original marks:",s1.marks)
s1.marks = 95
print("ravi's updated marks:",s1.marks)
print("Asha's marks:",s2.marks)

#You don't need to call the constructor again to update an attribute.
#Use dot notation (object.attribute) to update an attribute.
#Updating one object's instance variable does not affect another object's instance variable.
#You can create a new attribute directly, even if it wasn't defined in __init__().
#Direct assignment does not automatically validate the new value.