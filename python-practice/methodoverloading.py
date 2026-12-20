#Method overloading means using the same method name with different parameters.
#Python does not support traditional method overloading by defining multiple methods with the same name.
#Example using default arguments:
class Calculator:
    def add(self, a, b=0, c=0):
        print(a + b + c)
obj = Calculator()
obj.add(10)
obj.add(10, 20)
obj.add(10, 20, 30)
#Python doesn't support traditional method overloading,
# but we can achieve similar behaviour using default arguments and *args.
#Example using *args:
class Calculator:
    def add(self, *numbers):
        print(sum(numbers))
cal = Calculator()
cal.add(10, 20)
cal.add(10, 20, 30)
cal.add(10, 20, 30, 40)
#*numbers collects multiple positional arguments into a tuple.
#Overloading :
#Same method name with different parameters	
#Python doesn't support traditional overloading	
#Usually within one class	
#Example: add(a,b=0)

#Overriding :
#Same method name in parent and child
#Python supports overriding
#Requires inheritance
#Example: child changes parent's show()