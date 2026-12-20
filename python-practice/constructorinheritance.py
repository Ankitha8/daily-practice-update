#A child class can use the constructor of its parent class if it does not define its own constructor.
class Parent:
    def __init__(self):
        print("Parent constructor")
class Child(Parent):
    pass
c = Child()
#Constructor Overriding
#When a child class defines its own __init__() method, it overrides the parent's constructor.
class Parent:
    def __init__(self):
        print("Parent constructor")
class Child(Parent):
    def __init__(self):
        print("Child constructor")
c = Child()