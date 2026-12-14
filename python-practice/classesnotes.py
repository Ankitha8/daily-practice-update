class BankAccount:
    # 1. Constructor to set the account holder and initial balance
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance
    # 2. Method to deposit money
    def deposit(self, amount):
        # 3. Add the deposited amount to the existing balance
        self.balance += amount
# 4. Create an object for Ravi with a balance of 10000
account = BankAccount("Ravi", 10000)
# 5. Deposit 2000 into the account
account.deposit(2000)
# 6. Print the updated balance
print("Updated Balance:", account.balance)

class Employee:
      def __init__(self,name,salary):
       self.name = name
       self.salary = salary
      def display_name(self):
       print("Name:",self.name)
      def display_details(self):
       self.display_name()
      print("Salary:",self.salary)
e1 = Employee("Anu", 30000)
e1.display_details()

class BankAccount:
  def __init__(self,account_holder,balance):
    self.account_holder = account_holder
    self.balance = balance
  def show_holder(self):
    print("Name",self.account_holder)
  def show_account(self):
    self.show_holder()
    print("balance",self.balance)
a1 = BankAccount("Asha",40000)
a1. show_account()

class Mobile:
    # 1. Class variable shared by all objects
    brand = "Samsung"
    # 2. Constructor accepting model and price
    def __init__(self, model, price):
        # 3. Store model and price as instance variables
        self.model = model
        self.price = price

# 4. Create two objects
m1 = Mobile("Galaxy S24", 50000)
m2 = Mobile("Galaxy A55", 30000)
# 5. Print the brand, model, and price of both objects
print("Brand:", m1.brand, "Model:", m1.model, "Price:", m1.price)
print("Brand:", m2.brand, "Model:", m2.model, "Price:", m2.price)

class Employee:
    # 1. Class variable
    company = "Infosys"
    # 2. Constructor accepting name and salary
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
# 3. Create two employee objects
e1 = Employee("Anu", 60000)
e2 = Employee("Rahul", 75000)
# 4. Change the company name using the class name
Employee.company = "TCS"
# 5. Print both employees' company names
print(e1.company)
print(e2.company)


#Class variables are declared outside methods but inside the class.
#Instance variables are usually created using self inside methods.
#Objects share class variables.
#Each object maintains its own instance variables.
#You can access class variables using ClassName.variable or object.variable.
#You can access instance variables using object.variable.
#Attribute lookup rule:
#Python first checks whether the object has its own instance variable.
#If not found, Python checks the class variable.