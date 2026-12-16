#Difference between Instance, Class and Static methods
#Feature 	                          Instance method	 Class method	 Static method

#Decorator:	                             None	         @classmethod	  @staticmethod
#First parameter:                      	 self	             cls	        None
#Works with:	                         Object data	Class data	     Independent operations
#Access instance variables:	              Yes	       No, not directly	   No, not directly
#Access class variables:	              Yes	             Yes	      Not directly
#When do we use each?
#Instance method: When working with individual object data.
#Class method: When working with class-level data or creating alternative constructors.
#Static method: When performing a related utility task that doesn't need object or class data.
class Student:
    # Class variable
    school = "ABC School"
    # Constructor for instance variables
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    # Instance method
    def display(self):
        print(f"Name: {self.name}, Marks: {self.marks}, School: {Student.school}")
    # Class method
    @classmethod
    def change_school(cls, new_school):
        cls.school = new_school
    # Static method
    @staticmethod
    def is_pass(marks):
        return marks >= 35
# --- Example Usage ---
s1 = Student("Rahul", 78)
s2 = Student("Priya", 30)
s1.display()
print("Passed:", Student.is_pass(s1.marks))
# Update the school name using the class method
Student.change_school("XYZ International School")
s2.display()
print("Passed:", Student.is_pass(s2.marks))
