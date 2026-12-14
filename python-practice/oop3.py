#When a list is created as a class variable, all objects share the same list.
class Student:
    subjects = []

s1 = Student()
s2 = Student()

s1.subjects.append("Python")

print(s1.subjects)
print(s2.subjects)
#subjects is a class variable shared by both objects.
#If each object needs its own list, create it inside __init__() using self.
class Student:
      # Class variable shared by ALL instances
  subjects = []
# Create two student objects
student1 = Student()
student2 = Student()
# Add "Python" using only the first object
student1.subjects.append("Python")
# Print subjects for both objects
print("Student 1 subjects:", student1.subjects)
print("Student 2 subjects:", student2.subjects)
#Counting objects using class variables
#Syntax:class Employee:
    #count = 0
    #def __init__(self):
        #Employee.count += 1
#Every time an object is created, count increases by 1.
class Employee:
      # 1. Create a shared class variable
  count = 0
  def __init__(self, name):
    self.name = name
    # 2. Increase count inside __init__() whenever a new object is created
    Employee.count += 1
# 3. Create four employee objects
emp1 = Employee("Aarav")
emp2 = Employee("Priya")
emp3 = Employee("Rohan")
emp4 = Employee("Ananya")
# 4. Print the total number of employees
print("Total number of employees:", Employee.count)

