#multiple inheritance
#A child class inherits properties and methods from more than one parent class.
class Father:
    def father_property(self):
        print("Father owns a house")
class Mother:
    def mother_property(self):
        print("Mother owns a car")
class Child(Father, Mother):
    pass
obj = Child()
obj.father_property()
obj.mother_property()
#Multiple inheritance means inheriting from two or more parent classes.
#Python supports multiple inheritance.
#Parent class order matters.
#If both parents have a method with the same name, Python follows MRO (Method Resolution Order) to decide which method to call.
class Teacher:
    def teach(self):
        print("teaches the class")
class Singer:
    def sing(self):
        print("singer sings songs")
class Student(Teacher,Singer):
    pass
obj = Student()
obj.teach()
obj.sing()