# Creating a Student class
class Student:
    # Constructor: automatically runs when an object is created
    def __init__(self, name, age, marks): #initialises object attributes.
        # Storing values as instance attributes
        self.name = name #stores the name inside the object.
        self.age = age
        self.marks = marks
    # Method to display student details
    def display(self): #instance method

        print("Student Name:", self.name)
        print("Age:", self.age)
        print("Marks:", self.marks)
        print("-------------------")
# Creating three student objects
s1 = Student("Ravi", 21, 85)
s2 = Student("Asha", 22, 92)
s3 = Student("Kiran", 20, 76)
# Calling display method using each object
s1.display()
s2.display()
s3.display()

# Creating Employee class
class Employee:
    # Constructor
    def __init__(self, employee_name, salary, department):
        # Initialising employee attributes
        self.employee_name = employee_name
        self.salary = salary
        self.department = department
    # Method to calculate annual salary
    def calculate_annual_salary(self):
        # Monthly salary multiplied by 12
        annual_salary = self.salary * 12
        # Returning the calculated value
        return annual_salary
# Creating two employee objects
e1 = Employee("Rahul", 30000, "IT")
e2 = Employee("Priya", 40000, "HR")
# Calling the method and storing returned values
salary1 = e1.calculate_annual_salary()
salary2 = e2.calculate_annual_salary()
# Displaying employee details
print("Employee:", e1.employee_name)
print("Department:", e1.department)
print("Annual Salary:", salary1)
print("-------------------")
print("Employee:", e2.employee_name)
print("Department:", e2.department)
print("Annual Salary:", salary2)

# Creating BankAccount class
class BankAccount:
    # Constructor
    def __init__(self, account_holder, balance):
        # Initialising account attributes
        self.account_holder = account_holder
        self.balance = balance
    # Method to deposit money
    def deposit(self, amount):
        # Checking whether deposit amount is valid
        if amount <= 0:
            print("Deposit amount must be positive")
        else:
            # Adding amount to existing balance
            self.balance += amount
            print("Deposited:", amount)
            print("Updated Balance:", self.balance)
    # Method to withdraw money
    def withdraw(self, amount):
        # Checking whether withdrawal amount is valid
        if amount <= 0:
            print("Withdrawal amount must be positive")
        # Checking whether sufficient balance is available
        elif amount > self.balance:
            print("Insufficient Balance")
        else:
            # Deducting amount from balance
            self.balance -= amount
            print("Withdrawn:", amount)
            print("Updated Balance:", self.balance)
    # Method to check current balance
    def check_balance(self):
        # Returning current balance
        return self.balance
# Creating a bank account object
acc1 = BankAccount("Ravi", 10000)
# Displaying account holder
print("Account Holder:", acc1.account_holder)
# Depositing money
acc1.deposit(5000)
print("-------------------")
# Withdrawing money
acc1.withdraw(3000)
print("-------------------")
# Trying to withdraw more than available balance
acc1.withdraw(20000)
print("-------------------")
# Checking final balance
print("Final Balance:", acc1.check_balance())
