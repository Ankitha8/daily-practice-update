#Class methods – @classmethod
#Purpose: A class method works with the class itself rather than a particular object's data.
#Important points
#@classmethod is a decorator.
#cls refers to the class.
#Class methods use cls, not self, as their first parameter.
#They can access and modify class variables.
#Syntax:class Student:
    #school = "ABC School"

    #@classmethod
    #def display(cls):
        #print(cls.school)
#Calling syntax:Student.display()
class Student:
      # Class variable
  school = "ABC School"
  # Class method to modify the class variable
  @classmethod    #- @classmethod makes the method a class method.cls refers to the Student class.
  def change_school(cls):
    cls.school = "XYZ School"
# Print original school name
print("Before:", Student.school)
# Call the class method
Student.change_school()
# Print the updated school name
print("After:", Student.school)

#Alternative constructors allow us to create objects using different input formats.
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    @classmethod
    def from_string(cls, data):
        name, salary = data.split(",")
        return cls(name, int(salary))
e1 = Employee.from_string("Ravi,30000")
print(e1.name)
print(e1.salary)
#@classmethod → Defines a class method.
#cls → Refers to the class.
#from_string() → Alternative constructor name.
#split(",") → Separates name and salary.
#int(salary) → Converts salary into an integer.
#return cls(...) → Creates and returns a new object.
#from_string() is not a special Python keyword. It is a method name we choose.