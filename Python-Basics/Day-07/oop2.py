#A. Encapsulation
#Example:

class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def get_balance(self):
        return self.__balance


account = BankAccount(1000)

account.deposit(500)

print(account.get_balance())

#B. Polymorphism
#Example:

class Dog:
    def sound(self):
        print("Dog barks")


class Cat:
    def sound(self):
        print("Cat meows")


dog = Dog()
cat = Cat()

dog.sound()
cat.sound()

#Exercise 1 – Secure Bank Account
class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Invalid deposit amount")
        else:
            self.__balance += amount
            print("Deposited:", amount)

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount")
        elif amount > self.__balance:
            print("Insufficient balance")
        else:
            self.__balance -= amount
            print("Withdrawn:", amount)

    def get_balance(self):
        return self.__balance


account = BankAccount("Kannika", 2000)

account.deposit(500)
account.withdraw(300)

print("Available balance:", account.get_balance())

#Exercise 2 – Payment System using Polymorphism

class UPIPayment:
    def pay(self, amount):
        print("Paid", amount, "using UPI")


class CardPayment:
    def pay(self, amount):
        print("Paid", amount, "using Card")


def process_payment(payment, amount):
    payment.pay(amount)


upi = UPIPayment()
card = CardPayment()

process_payment(upi, 1500)
process_payment(card, 2500)