#Calling One Method Inside Another Method
# What is calling one method inside another method?
#A method is a function defined inside a class.
#Python allows one method to call another method belonging to the same class.
#This is called calling a method inside another method.
#We use self.method_name() to call another instance method inside the same class.
#It helps us reuse existing code instead of writing the same code repeatedly.
#Why do we call one method inside another method?
#To avoid code repetition.
#To improve code reusability.
#To make code shorter and cleaner.
#To divide large tasks into smaller methods.
#To make programs easier to understand and maintain.
#To avoid writing the same logic in multiple places.
# 1.3 Syntax
class ClassName:    
    def method1(self):        # Method 1 statements    
        def method2(self):        
            self.method1()  # Calling method1 inside method2
# 1.6 Important rules
#Use self.method_name() to call another instance method inside the same class.
#Use self as the first parameter of an instance method.
#You do not need to create another object to call another instance method of the same object.
#The method being called must be available on the object.
#If a method requires arguments, pass the required arguments.
#Use self.attribute to access the current object's attributes.
# 1.7 Difference between these statements
self.display_name()
#Calls the display_name() method inside the class.
e1.display_name()
#Calls the method using the object outside the class.
self.display_name
#Refers to the method but does not execute it.
# 1.8 Do's
#Use self.method_name() when calling another instance method.
#Give methods meaningful names.
#Divide complex operations into smaller methods.
#Reuse methods whenever the same operation is required.
# 1.9 Don'ts
#Don't forget parentheses () when you want to execute a method.
#Don't forget self in instance method definitions.
#Don't unnecessarily create multiple objects just to call methods on the current object.
#Don't repeat the same code when an existing method can be reused.

#Difference Between print() and return
# 2.1 What is print()?
#print() is a built-in Python function.
#It displays information on the screen.
#It is mainly used to show messages, values and results.
#print() does not send the displayed value back to the calling statement.
#A function or method that uses only print() and has no explicit return statement automatically returns None.
# 2.2 Syntax of print()
def method_name():   
    print(value)
# 2.4 What is return?
#return is a keyword in Python.
#It sends a value from a function or method back to the place where it was called.
#It allows us to store the result in a variable.
#It allows us to reuse the result in other calculations.
#It immediately exits the current function or method.
#Statements written after an executed return are not executed.
# 2.5 Syntax of return
def method_name():    
    return value
