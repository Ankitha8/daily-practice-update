#Static Methods – @staticmethod
#A static method is used to perform a task related to a class, but it does not need object data (self) or class data (cls).
#Syntax:
# class ClassName:
    #@staticmethod
    #def method_name():
        # code
        #pass
class Calculator:
    @staticmethod
    def add(a, b):
        return a + b
print(Calculator.add(10, 20))
#Important points
#@staticmethod defines a static method.
# It does not take self or cls automatically.
#It cannot directly access instance or class variables.
#It is generally called using the class name.
#It is useful for independent utility operations related to the class.
class Calculator:
    @staticmethod
    def multiply(a, b):
        return a * b
# Call the static method using the class name
result = Calculator.multiply(5, 4)
# Print the result
print(result)
