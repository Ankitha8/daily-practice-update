#A list of objects means storing multiple objects of the same or different classes inside one list.
#we use a list of objects:
#To store multiple objects together,To manage data easily,To access objects using indexes.
#To loop through objects and display their details.
#Syntax: list_name = [object1, object2, object3]
# Creating a class
class Student:
    # Constructor
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
# Creating objects
s1 = Student("Ravi", 85)
s2 = Student("Asha", 90)
s3 = Student("Kiran", 78)
# Storing objects inside a list
students = [s1, s2, s3]
# Accessing objects using indexes
print(students[0].name)
print(students[1].name)
print(students[2].name)

#Instead of printing every object separately, we can use a for loop.
#for student in students:
    #print(student.name, student.marks)
#students contains three objects.
#for student in students takes one object at a time.
#student.name accesses that object's name.
#student.marks accesses that object's marks.
#The loop repeats until all objects are processed.

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
e1 = Employee("Ravi", 30000)
e2 = Employee("Asha", 40000)
e3 = Employee("Kiran", 35000)
employees = [e1, e2, e3]
for employee in employees:
    print(employee.name, employee.salary)
#Create objects before adding them to the list.
#Use square brackets [] to create the list.
#Use indexes to access individual objects.
#Use a for loop to process all objects.
#Use dot notation to access an object's attributes.