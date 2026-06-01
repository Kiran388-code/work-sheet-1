# class A:
#     print(" A is Eating")
#     pass
# class B(A):
#     def eat(self):
#      print(" B is Eating")
#      pass
# class C(B):
#     def eat(self):
#      super().eat()
#     print(" C is Eating")
#     pass
# a1 = C()
# a1.eat()

#  Inheritance Allows one class (chaild/ subclass) to inherit the attributes and methods of another class 
# (parent/ superclass). This promotes code reusability and establishes a natural hierarchical relationship 
# between classes.

#  Types of Inheritance:
# 1. Single Inheritance: A child class inherits from a single parent class.
# 2. Multiple Inheritance: A child class inherits from multiple parent classes.
# 3. Multilevel Inheritance: A child class inherits from a parent class, which in turn inherits from another parent class.
# 4. Hierarchical Inheritance: Multiple child classes inherit from a single parent class.
# 5. Hybrid Inheritance: A combination of two or more types of inheritance.

 # Example of Single Inheritance
class Animal:
    def eat(self):
        print("Animal is eating")
class Dog(Animal):
    def bark(self):
        print("Dog is barking")
d1 = Dog()
d1.eat()  # Inherited method from Animal class   
d1.bark()  # Direct method from Dog class

# Example of Multiple Inheritance

