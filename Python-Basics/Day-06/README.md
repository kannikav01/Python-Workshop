
# Day 06 - Python Inheritance

## 1. What is Inheritance?

Inheritance is an important concept in Object-Oriented Programming (OOP).

It allows one class to acquire the properties and methods of another class. It helps reuse existing code and reduces code duplication.

Example:
```python
class Animal:
    def eat(self):
        print("Animal is eating")

class Dog(Animal):
    def bark(self):
        print("Dog is barking")

dog = Dog()
dog.eat()
dog.bark()
```

Here, the Dog class inherits the eat() method from the Animal class.

## 2. Parent Class vs Child Class

- **Parent Class:** The class whose properties and methods are inherited by another class. It is also called the base class.
- **Child Class:** The class that inherits properties and methods from the parent class. It is also called the derived class.

Example:
```python
class Vehicle:  # Parent class
    def start(self):
        print("Vehicle started")

class Car(Vehicle):  # Child class
    def drive(self):
        print("Car is driving")
```

## 3. How does super() work?

The `super()` function is used to access methods from the parent class inside the child class.

It is commonly used to call the parent class constructor (`__init__`) and reuse its initialization code.

Example:
```python
class Person:
    def __init__(self, name):
        self.name = name

class Student(Person):
    def __init__(self, name, age):
        super().__init__(name)
        self.age = age

student = Student("Kannika", 21)

print(student.name)
print(student.age)
```

Here, `super().__init__(name)` calls the parent class constructor.

## 4. What is Method Overriding?

Method overriding happens when a child class provides its own implementation of a method that is already defined in the parent class.

Example:
```python
class Animal:
    def sound(self):
        print("Animal makes a sound")

class Dog(Animal):
    def sound(self):
        print("Dog barks")

dog = Dog()
dog.sound()
```

Output:
```text
Dog barks
```

The child class overrides the parent class method.

## 5. Exercises

### Exercise 1: Single Inheritance
Created a parent class and a child class to understand how a child class inherits methods and properties from its parent class.

### Exercise 2: Method Overriding
Practised overriding a parent class method by providing a different implementation in the child class.

## 6. How to Run the Python File

1. Open the project folder in VS Code.
2. Open the terminal.
3. Navigate to the Day-05 folder.
4. Run the Python file using:

```bash
py inheritance.py
```

Alternatively:

```bash
python inheritance.py
```

## Key Learnings

- Understanding inheritance in Python.
- Difference between parent and child classes.
- Reusing code through inheritance.
- Using the super() function.
- Understanding method overriding.
- Practising Object-Oriented Programming (OOP).
