#The __str__() method controls what gets displayed when we print an object.
# __str__() is a special method.
# It is automatically called when you use print(object).
# It must return a string.
# It uses self to access object attributes.
# It should use return, not print().
#Syntax:def __str__(self):
    #return "your message"
class Mobile:
    def __init__(self, brand, model, price): #__init__() correctly initializes all three instance variables.
        self.brand = brand
        self.model = model
        self.price = price
    def __str__(self): #__str__() correctly returns a formatted string.
        return f"Brand: {self.brand}, Model: {self.model}, Price: ₹{self.price:,}" #f-string accesses attributes using self.
# Creating two Mobile objects #₹{self.price:,} displays the price with comma formatting.
mobile1 = Mobile("Samsung", "Galaxy S24", 79999)
mobile2 = Mobile("Apple", "iPhone 15", 79900)
# Displaying their details using print()
print(mobile1) #print(mobile1) automatically calls __str__().
print(mobile2)
