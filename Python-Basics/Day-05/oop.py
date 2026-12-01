#1
class Student:
    def display(self):
        print("Welcome to Python OOP")

# Creating an object
s1 = Student()

# Calling the method
s1.display()

#Constructor – __init__()
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)

s1 = Student("Kannika", 22)
s1.display()

#Exercise 1 – Student management class
class Student:
    def __init__(self, name, m1, m2, m3):
        self.name = name
        self.m1 = m1
        self.m2 = m2
        self.m3 = m3

    def calculate_average(self):
        return (self.m1 + self.m2 + self.m3) / 3

    def display(self):
        average = self.calculate_average()

        print("Student:", self.name)
        print("Average:", round(average, 2))

        if average >= 40:
            print("Result: Pass")
        else:
            print("Result: Fail")


s1 = Student("Kannika", 80, 75, 90)
s1.display()

#Exercise 2 – Bank account management
class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Deposited:", amount)
        else:
            print("Invalid deposit amount")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount")
        elif amount > self.balance:
            print("Insufficient balance")
        else:
            self.balance -= amount
            print("Withdrawn:", amount)

    def display_balance(self):
        print("Account holder:", self.name)
        print("Available balance:", self.balance)


account = BankAccount("Kannika", 1000)
account.deposit(500)
account.withdraw(300)
account.display_balance()