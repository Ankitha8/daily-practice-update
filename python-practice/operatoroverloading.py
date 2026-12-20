#Operator Overloading:
#Giving a special meaning to operators such as +, -, == for objects of our own classes.
class Book:
    def __init__(self, pages):
        self.pages = pages

    def __add__(self, other):
        return self.pages + other.pages
b1 = Book(100)
b2 = Book(200)
print(b1 + b2)
#__add__() is a special method.
#It defines what happens when we use +.
#b1 + b2 internally calls b1.__add__(b2).
#It adds the pages of both books.

#+ :__add__(),-	:__sub__(),*__mul__(),==__eq__(),<__lt__(),>__gt__(),len()	__len__()
#Operator overloading means defining how operators behave with objects using special methods called dunder methods.
#Built-in Polymorphism:The same built-in function works with different types of objects.
print(len("Python"))
print(len([10, 20, 30]))
print(len((1, 2, 3, 4)))
#len() works with strings,len() works with lists,len() works with tuples.
#The same function behaves appropriately for different data types.