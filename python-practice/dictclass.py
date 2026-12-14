#__dict__ is a special attribute that stores an object's attributes in dictionary format.
#object.__dict__ return It returns a dictionary containing the object's instance variables and their values.
#each regular Python object has its own instance __dict__, unless its class uses features such as __slots__ that prevent it.
#An object's __dict__ normally stores its instance variables, not class variables. Class variables are stored in the class's __dict__.
#object.__dict__ Stores instance attributes	, Belongs to an object
#ClassName.__dict__ Stores class attributes and methods,Belongs to a class

class Employee: #Creating a class named Employee
    def __init__(self, name, salary): #Constructor: automatically runs when an object is created
        self.name = name #Storing name in the object's instance variable
        self.salary = salary #Storing salary in the object's instance variable

e1 = Employee("Ravi", 30000) #Creating the first Employee object
e2 = Employee("Asha", 40000) #Creating the second Employee object

print(e1.__dict__) #Displaying the instance variables of the first object
print(e2.__dict__) #Displaying the instance variables of the second object

#e1.__dict__                  # Object's instance variables
#Employee.__dict__            # Class attributes and methods
#e1.__dict__["salary"]        # Access salary through dictionary


