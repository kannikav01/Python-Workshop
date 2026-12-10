
# Day 07 - Python OOP: Encapsulation and Polymorphism

## 1. What is Encapsulation?

Encapsulation is an Object-Oriented Programming (OOP) concept that combines data and related methods inside a class while controlling how the data is accessed or modified.

It helps protect an object's data from being changed carelessly.

Example:
```python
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
```

Output:
```text
1500
```

### What is `__balance`?

- The double underscore makes the attribute subject to Python's name mangling.
- It discourages direct access from outside the class.
- The balance can be accessed through methods such as `get_balance()`.

Note: Python does not provide strictly private attributes. Name mangling is not a security mechanism.

## 2. What is Polymorphism?

Polymorphism means "many forms".

It allows different classes to have methods with the same name but different implementations.

Example:
```python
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
```

Output:
```text
Dog barks
Cat meows
```

Both classes use the same method name `sound()`, but their behaviours are different.

## 3. Encapsulation vs Polymorphism

| Encapsulation | Polymorphism |
|---|---|
| Controls access to object data. | Allows different behaviours through a common interface. |
| Protects data from careless modification. | Supports flexibility and code reusability. |
| Example: `__balance` | Example: `pay()` |

## 4. Exercises

### Exercise 1: Secure Bank Account

Created a `BankAccount` class using encapsulation.

Implemented the following features:

- Stored the account holder's name.
- Stored the balance using `__balance`.
- Created a `deposit()` method.
- Created a `withdraw()` method.
- Validated deposit and withdrawal amounts.
- Prevented withdrawals greater than the available balance.
- Created a `get_balance()` method to retrieve the balance.

Sample Output:
```text
Deposited: 500
Withdrawn: 300
Available balance: 2200
```

Extra challenge: Tested insufficient balance handling when attempting to withdraw more money than available.

### Exercise 2: Payment System Using Polymorphism

Created two classes:

- `UPIPayment`
- `CardPayment`

Both classes contain a method called `pay(amount)` with different implementations.

Created a common function called `process_payment()` that accepts different payment objects and calls their `pay()` method.

Sample Output:
```text
Paid 1500 using UPI
Paid 2500 using Card
```

### How does `process_payment()` work?

The function accepts a payment object and calls its `pay()` method.

It works with different payment objects without needing to know their specific class. This demonstrates polymorphism.

## 5. Common Mistakes to Avoid

- Avoid accessing `__balance` directly outside the class.
- Always validate deposit amounts.
- Check the available balance before withdrawing.
- Use the same method name `pay()` in different payment classes.
- Avoid hardcoding payment classes inside `process_payment()`.

## 6. How to Run the Python File

1. Open the Python-Workshop project in VS Code.
2. Open the terminal.
3. Navigate to the Day-07 folder.
4. Run the Python file using:

```bash
py encapsulation_polymorphism.py
```

Alternatively:

```bash
python encapsulation_polymorphism.py
```

## 7. Key Learnings

- Understanding encapsulation in Python.
- Understanding polymorphism.
- Using double underscores for name mangling.
- Controlling access to object data using methods.
- Implementing different behaviours using the same method name.
- Creating reusable functions for different objects.
- Understanding real-world applications of OOP concepts.

## 8. Interview Preparation

**Question: What is the difference between encapsulation and abstraction?**

- Encapsulation protects and controls access to an object's internal data.
- Abstraction hides implementation details and exposes only essential functionality.
