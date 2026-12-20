# 1.Create a parent class Shape with an area() method. Override it in Circle and Rectangle.
#Create parent class,Create child classes,Override area() in each child,Call using objects.
class Shape: # Define a base (parent) class named Shape
    def area(self): # Define an area method as a blueprint for child classes
        pass # Do nothing here; subclasses will provide their own formula
class Circle(Shape): # Define a Circle class that inherits from Shape
    def __init__(self, radius): # Constructor method that runs automatically when a Circle object is created
       self.radius = radius  # Store the passed radius value inside this specific Circle object
    def area(self):# Override the parent's area() method with the circle area formula
        return 3.14 * self.radius ** 2 # Calculate pi * r^2 and send the result back
class Rectangle(Shape): # Define a Rectangle class that also inherits from Shape
    def __init__(self, length, width):  # Constructor method that takes length and width when creating a Rectangle
        self.length = length # Store the passed length value inside this Rectangle object
        self.width = width  # Store the passed width value inside this Rectangle object
    def area(self):# Override the parent's area() method with the rectangle area formula
        return self.length * self.width # Calculate length * width and send the result back
# Create a list containing one Circle object (radius 5) and one Rectangle object (10x4)
shapes = [Circle(5), Rectangle(10, 4)]
for shape in shapes: # Loop through each shape object in the shapes list one by one
    print(shape.area()) # Call each object's own area() method and print the returned value (78.5, then 40)

#2.Create a BankAccount class with a private balance and deposit and withdraw methods.
class BankAccount:                          # Create a BankAccount class
    def __init__(self, balance):            # Constructor to set the starting balance
        self.__balance = balance            # Store balance as a private variable
    def deposit(self, amount):              # Method to add money
        if amount > 0:                      # Check if deposit amount is positive
            self.__balance += amount        # Add amount to the balance
        else:                               # Otherwise
            print("Invalid amount")         # Show error message
    def withdraw(self, amount):             # Method to take out money
        if 0 < amount <= self.__balance:    # Check if amount is valid and enough funds exist
            self.__balance -= amount        # Subtract amount from the balance
        else:                               # Otherwise
            print("Invalid withdrawal")     # Show error message
    @property                               # Make balance readable like a variable
    def balance(self):                      # Getter method for the private balance
        return self.__balance               # Return the current balance
b = BankAccount(5000)                       # Create an account with 5000
b.deposit(1000)                             # Deposit 1000 (balance becomes 6000)
b.withdraw(2000)                            # Withdraw 2000 (balance becomes 4000)
print(b.balance)                            # Print the final balance (4000)
