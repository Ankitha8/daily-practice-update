#Duck Typing: Python focuses on what an object can do rather than which class it belongs to.
class Dog:
    def sound(self):
        print("Barks")
class Person:
    def sound(self):
        print("Speaks")
def make_sound(obj):
    obj.sound()
d = Dog()
p = Person()
make_sound(d)
make_sound(p)
#Dog and Person are unrelated classes,Both have a sound() method.
#Python allows both objects to be passed to make_sound().
#duck typing is If an object supports the required behaviour, Python allows it to be used, regardless of its class.
#Duck typing means Python focuses on an object's behaviour (methods) rather than its class or type.
#real life example:Different people can use the same ATM machine even though they have different bank accounts.
class Dog:                 #Creates Dog class
    def sound(self):
        print("Dog barks")
class Cat:                 #Creates Cat class
    def sound(self):
        print("Cat meows")
class Cow:                 #Creates Cow class
    def sound(self):          #Same method in all classes
        print("Cow moos")
def make_sound(animal):      #Accepts an object
    animal.sound()          #Calls that object's sound method
d = Dog()
c = Cat()
co = Cow()
make_sound(d)         #Passes Dog object
make_sound(c)           #Passes Cat object
make_sound(co)
#Dog, Cat and Cow are separate classes.They don't inherit from a common parent.
#All three have the same sound() method.Python can use all three objects with make_sound().