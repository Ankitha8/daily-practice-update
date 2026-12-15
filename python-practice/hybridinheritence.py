#Hybrid Inheritance
#Hybrid inheritance is a combination of two or more types of inheritance.
#eg:A combination of hierarchical and multiple inheritance.
class A:
    def show(self):
        print("Class A")
class B(A):
    pass
class C(A):
    pass
class D(B, C):
    pass
obj = D()
obj.show()
#B and C inherit from A (hierarchical).
#D inherits from both B and C (multiple).
#Therefore, this is hybrid inheritance