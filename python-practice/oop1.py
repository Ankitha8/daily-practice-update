#Create an Employee class with name, salary and department. 
#Create three objects and display their details using a method.
class Employee:                                      # Create a class
    def __init__(self, name, salary, department):   # Constructor
        self.name = name                            # Store employee name
        self.salary = salary                        # Store employee salary
        self.department = department                # Store department
    def display(self):                               # Create an instance method
        print("Name:", self.name)                    # Display name
        print("Salary:", self.salary)                # Display salary
        print("Department:", self.department)        # Display department
e1 = Employee("Ravi", 30000, "IT")                   # Create first object
e2 = Employee("Asha", 40000, "HR")                   # Create second object
e3 = Employee("Rahul", 35000, "Finance")             # Create third object
e1.display()                                         # Call method using first object
e2.display()                                         # Call method using second object
e3.display()                                         # Call method using third object
#Create two employee objects. 
#Increase the first employee's salary by 10% using a method and display both salaries.
class Employee:                           # Create a class
    def __init__(self, name, salary):     # Constructor
        self.name = name                  # Store employee name
        self.salary = salary              # Store employee salary
    def increment(self):                  # Create increment method
        self.salary = self.salary + (self.salary * 0.10)
        # Increase salary by 10%
    def display(self):                    # Create display method
        print(self.name, self.salary)     # Display name and salary
e1 = Employee("Ravi", 30000)              # First employee object
e2 = Employee("Asha", 40000)              # Second employee object
e1.increment()                            # Increase only Ravi's salary
e1.display()                              # Display Ravi's updated salary
e2.display()                              # Display Asha's original salary
#Create a Student class with name and marks.
# Create calculate_grade() and report() methods. The report method should call the calculate_grade method.
class Student:                              # Create a class
    def __init__(self, name, marks):        # Constructor
        self.name = name                    # Store student name
        self.marks = marks                  # Store student marks
    def calculate_grade(self):              # Create grade method
        if self.marks >= 90:                # Check if marks are 90 or above
            return "A"                      # Return A grade
        elif self.marks >= 75:              # Check if marks are 75 or above
            return "B"                      # Return B grade
        elif self.marks >= 50:              # Check if marks are 50 or above
            return "C"                      # Return C grade
        else:
            return "Fail"                   # Return Fail
    def report(self):                       # Create report method
        grade = self.calculate_grade()      # Call another method using self
        print("Name:", self.name)           # Display student name
        print("Marks:", self.marks)         # Display student marks
        print("Grade:", grade)              # Display calculated grade
s1 = Student("Ravi", 85)                    # Create first student
s2 = Student("Asha", 95)                    # Create second student
s1.report()                                 # Display first student report
s2.report()                                 # Display second student report
#Create three Employee objects. Display their __dict__, directly update one employee's salary 
# and check whether the other employees remain unchanged.
class Employee:                              # Create a class
    def __init__(self, name, salary):        # Constructor
        self.name = name                     # Store employee name
        self.salary = salary                 # Store employee salary
e1 = Employee("Ravi", 30000)                 # Create first object
e2 = Employee("Asha", 40000)                 # Create second object
e3 = Employee("Rahul", 50000)                # Create third object
print(e1.__dict__)                           # Display first object's attributes
print(e2.__dict__)                           # Display second object's attributes
print(e3.__dict__)                           # Display third object's attributes
e1.salary = 35000                             # Directly update first object's salary
print("After updating salary:")              # Display heading
print(e1.__dict__)                           # Display updated first object
print(e2.__dict__)                           # Display second object
print(e3.__dict__)                           # Display third object
