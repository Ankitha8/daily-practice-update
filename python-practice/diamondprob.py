#The diamond problem occurs when a class inherits from two classes that share the same parent.
class A:
    def show(self):
        print("A")
class B(A):
    pass
class C(A):
    pass
class D(B, C):
    pass
d = D()
d.show()
#Because Python uses MRO to decide which method to execute and avoids calling the shared ancestor multiple times in a cooperative super() chain.
#Python uses MRO and C3 linearization to determine a consistent method search order.
#C3 Linearization is the algorithm Python uses to calculate MRO.
class A:
    pass
class B(A):
    pass
class C(A):
    pass
class D(B, C):
    pass
print(D.mro())
#C3 Linearization calculates MRO,MRO determines the method searching order,Python follows this order when calling methods.
#C3 Linearization It is the algorithm Python uses to create a consistent Method Resolution Order