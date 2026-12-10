#A. Inheritance with constructors
class Person:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        print("My name is", self.name)


class Developer(Person):
    def code(self):
        print(self.name, "writes Python code")


d1 = Developer("Kannika")

d1.introduce()
d1.code()

#B. Understanding super()
#super() lets a child class call methods from its parent class.

class Person:
    def __init__(self, name):
        self.name = name


class Developer(Person):
    def __init__(self, name, language):
        super().__init__(name)
        self.language = language


d1 = Developer("Kannika", "Python")

print(d1.name)
print(d1.language)

#C. Method overriding

class Animal:
    def sound(self):
        print("Animal makes a sound")


class Dog(Animal):
    def sound(self):
        print("Dog barks")


d = Dog()
d.sound()

#exercise 1 – Employee and Developer

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display_details(self):
        print("Employee name:", self.name)
        print("Salary:", self.salary)


class Developer(Employee):
    def __init__(self, name, salary, language):
        super().__init__(name, salary)
        self.language = language

    def display_details(self):
        super().display_details()
        print("Programming language:", self.language)


d1 = Developer("Kannika", 30000, "Python")
d1.display_details()

#exercise 2 – Method overriding

class Shape:
    def area(self):
        pass


class Rectangle(Shape):
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        return self.length * self.breadth


class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side * self.side


r = Rectangle(10, 5)
s = Square(5)

print("Rectangle area:", r.area())
print("Square area:", s.area())