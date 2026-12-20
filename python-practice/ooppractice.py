#OOP stands for Object-Oriented Programming. It is a programming approach that organizes code using classes and objects. It helps us reuse code and organize data and methods together.
#A class is a blueprint used to create objects, whereas an object is an instance of a class.
#A constructor initializes an object when it is created, and Python uses the __init__() method to initialize the object's attributes automatically.
#self refers to the current object of a class and is used to access its instance variables and methods; it is not a Python keyword.
#Instance variables belong to individual objects and can have different values for each object, whereas class variables are shared by all instances of a class.
#Instance methods use self to access instance data, class methods use cls to access class-level data and use @classmethod, while static methods do not require self or cls and use @staticmethod.
#Inheritance allows a child class to acquire attributes and methods from a parent class, promoting code reusability; its five types are single, multiple, multilevel, hierarchical and hybrid inheritance.
#Polymorphism means many forms and allows the same method or operator to behave differently depending on the object or data type.
#Method overriding occurs when a child class provides its own implementation of a method already defined in the parent class.
#Method overloading means using the same method name with different parameters (Python supports similar behavior using default arguments and *args), whereas method overriding occurs when a child class redefines a parent class method.
#Encapsulation means bundling data and methods inside a class and controlling access to the data using public, protected (_name) and private (__name) naming conventions, along with getters, setters and @property.
#Abstraction hides implementation details and shows only essential features, whereas encapsulation bundles data and methods together and controls how the data is accessed or modified.
#super() is used to access methods from a parent class, commonly to call the parent class constructor, and it also supports method resolution in inheritance.
#__str__() returns a user-friendly string representation of an object, whereas __repr__() returns a developer-friendly representation of an object.
#== checks whether two objects have equal values, whereas is checks whether two variables refer to the exact same object in memory.
#Multiple inheritance is a feature in which a child class inherits attributes and methods from more than one parent class.
#MRO (Method Resolution Order) is the exact sequence Python follows to search for a method or attribute across a class inheritance hierarchy, and it can be checked using ClassName.mro().
#__new__() creates and returns a new object, whereas __init__() initializes that object's attributes; __new__() runs first, followed by __init__()
#Duck typing is a programming style where an object's suitability is determined by the methods and attributes it has rather than its actual class or inheritance hierarchy.
#Operator overloading allows standard operators such as +, -, * and == to behave differently with custom objects using special methods like __add__(), __sub__() and __eq__().