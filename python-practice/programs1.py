#3.Create a Money class supporting +, == and <.
class Money:                                      # Define a class named Money
    def __init__(self, amount):                   # Constructor to initialize the object
        self.amount = amount                      # Store the amount inside the object
    def __add__(self, other):                     # Define how the '+' operator works
        return Money(self.amount + other.amount)  # Add both amounts and return a new Money object
    def __eq__(self, other):                      # Define how the '==' operator works
        return self.amount == other.amount        # Return True if both amounts are equal
    def __lt__(self, other):                      # Define how the '<' operator works
        return self.amount < other.amount         # Return True if first amount is smaller
m1 = Money(100)                                   # Create first Money object with amount 100
m2 = Money(200)                                   # Create second Money object with amount 200
m3 = m1 + m2                                      # Call __add__ to create m3 with amount 300
print(m3.amount)                                  # Print m3's amount (Output: 300)
print(m1 == m2)                                   # Call __eq__ to check if equal (Output: False)
print(m1 < m2)                                    # Call __lt__ to check if smaller (Output: True)

#4.Create a Student class where marks must be between 0 and 100.
class Student:                          # Define Student class
    def __init__(self, marks):          # Constructor running on object creation
        self.marks = marks              # Calls marks setter to validate initial marks
    @property                           # Turn marks method into a getter property
    def marks(self):                    # Getter for marks
        return self.__marks             # Return mangled private marks value
    @marks.setter                       # Define setter for marks assignment
    def marks(self, value):             # Setter receiving new value
        if 0 <= value <= 100:           # Check if marks are in valid range
            self.__marks = value        # Save valid marks in private attribute
        else:                           # Run if marks are out of range
            print("Invalid marks")      # Print error message; old value stays
s = Student(90)                         # Create Student object with 90 marks
print(s.marks)                          # Print 90 via marks getter
s.marks = 150                           # Try setting 150; prints "Invalid marks"
print(s.marks)                          # Still prints 90

#5.Create Email, SMS and WhatsApp classes with a common send() method. Use one function to send notifications.
class Email:                              # Define Email class
    def send(self):                       # Define send method for Email
        print("Sending Email")            # Print email message
class SMS:                                # Define SMS class
    def send(self):                       # Define send method for SMS
        print("Sending SMS")              # Print SMS message
class WhatsApp:                           # Define WhatsApp class
    def send(self):                       # Define send method for WhatsApp
        print("Sending WhatsApp message") # Print WhatsApp message
def notify(channel):                      # Function taking any channel object
    channel.send()                        # Call send() on the given object
notify(Email())                           # Create Email object and send
notify(SMS())                             # Create SMS object and send
notify(WhatsApp())                        # Create WhatsApp object and send
