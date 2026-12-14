#Create a BankAccount class with account holder and balance. 
#Create deposit and withdraw methods. Prevent withdrawal when the balance is insufficient.
class BankAccount:                              # Create a class
    def __init__(self, account_holder, balance): # Constructor
        self.account_holder = account_holder    # Store account holder
        self.balance = balance                  # Store initial balance
    def deposit(self, amount):                  # Create deposit method
        self.balance = self.balance + amount    # Add amount to balance
        print("Deposited:", amount)              # Display deposited amount
    def withdraw(self, amount):                 # Create withdrawal method
        if amount <= self.balance:              # Check sufficient balance
            self.balance = self.balance - amount # Deduct amount
            print("Withdrawn:", amount)          # Display withdrawn amount
        else:
            print("Insufficient balance")        # Display error message
    def display(self):                          # Create display method
        print("Account holder:", self.account_holder)
        print("Balance:", self.balance)          # Display current balance
b1 = BankAccount("Ravi", 5000)                   # Create first account
b2 = BankAccount("Asha", 10000)                  # Create second account
b1.deposit(2000)                                 # Deposit into first account
b1.withdraw(3000)                                # Withdraw from first account
b1.withdraw(10000)                               # Try insufficient withdrawal
b1.display()                                     # Display first account
b2.display()                                     # Display second account

#Create five Employee objects, store them in a list and use max() and lambda to find the employee with the highest salary.
class Employee:                                  # Create a class
    def __init__(self, name, salary):            # Constructor
        self.name = name                         # Store employee name
        self.salary = salary                     # Store employee salary
e1 = Employee("Ravi", 30000)                     # First employee
e2 = Employee("Asha", 50000)                     # Second employee
e3 = Employee("Rahul", 40000)                    # Third employee
e4 = Employee("Priya", 60000)                    # Fourth employee
e5 = Employee("Kiran", 35000)                    # Fifth employee
employees = [e1, e2, e3, e4, e5]                 # Store objects in a list
highest = max(employees, key=lambda e: e.salary)
# max() finds the object with the highest salary
# lambda e: e.salary tells max() to compare salaries
print("Highest paid employee:", highest.name)    # Display employee name
print("Salary:", highest.salary)                 # Display highest salary
#Create a ShoppingCart class with an empty list called items. 
#Create methods to add, remove and display items. Create two separate cart objects.
class ShoppingCart:                       # Create a class
    def __init__(self):                    # Constructor
        self.items = []                    # Create an empty list for each object
    def add_item(self, item):              # Create add method
        self.items.append(item)            # Add item to the list
    def remove_item(self, item):           # Create remove method
        if item in self.items:             # Check whether item exists
            self.items.remove(item)        # Remove the item
        else:
            print("Item not found")        # Display if item is missing
    def display(self):                     # Create display method
        print("Cart items:", self.items)   # Display all items
c1 = ShoppingCart()                        # Create first cart
c2 = ShoppingCart()                        # Create second cart
c1.add_item("Laptop")                      # Add item to first cart
c1.add_item("Mouse")                       # Add another item to first cart
c2.add_item("Mobile")                      # Add item to second cart
c1.remove_item("Mouse")                    # Remove Mouse from first cart
c1.display()                               # Display first cart
c2.display()                               # Display second cart
#Create a Product class with a class variable company = "Amazon". Add instance variables product_name and price.
# Create three objects and change the company name using the class name.
class Product:                              # Create a class
    company = "Amazon"                      # Class variable
    def __init__(self, product_name, price): # Constructor
        self.product_name = product_name    # Instance variable
        self.price = price                  # Instance variable
    def display(self):                      # Create display method
        print("Company:", Product.company)  # Access class variable
        print("Product:", self.product_name) # Display product name
        print("Price:", self.price)          # Display product price
p1 = Product("Laptop", 50000)               # Create first product
p2 = Product("Mobile", 20000)               # Create second product
p3 = Product("Headphones", 3000)             # Create third product
Product.company = "Flipkart"                # Change class variable using class name
p1.display()                                # Display first product
p2.display()                                # Display second product
p3.display()                                # Display third product
#Create a Book class with title, author and available. Create borrow_book() and return_book() methods. 
#Prevent borrowing if the book is unavailable.
class Book:                                  # Create a class
    def __init__(self, title, author):       # Constructor
        self.title = title                   # Store book title
        self.author = author                 # Store author
        self.available = True                # Initially book is available
    def borrow_book(self):                   # Create borrow method
        if self.available == True:           # Check book availability
            self.available = False           # Mark book unavailable
            print("Book borrowed successfully")
        else:
            print("Book is not available")   # Display unavailable message
    def return_book(self):                   # Create return method
        if self.available == False:          # Check if book was borrowed
            self.available = True            # Make book available again
            print("Book returned successfully")
        else:
            print("Book is already available")
    def display(self):                       # Create display method
        print("Title:", self.title)          # Display title
        print("Author:", self.author)        # Display author
        print("Available:", self.available)  # Display availability
b1 = Book("Python Basics", "John")           # Create first book
b2 = Book("Java Basics", "David")            # Create second book
b1.borrow_book()                             # Borrow first book
b1.borrow_book()                             # Try borrowing again
b1.return_book()                             # Return first book
b1.display()                                 # Display first book
b2.display()                                 # Display second book


