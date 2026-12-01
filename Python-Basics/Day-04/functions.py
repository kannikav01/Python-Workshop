#1 
def greet(name):
    return "Hello, " + name

message = greet("Kannika")
print(message)

#2 Parameters and return values:
def add(a, b):
    result = a + b
    return result

answer = add(10, 20)
print(answer)

#3 Default parameters:
def greet(name="Guest"):
    print("Welcome", name)

greet()
greet("Kannika")

#Exercise 1 – Even or odd using functions
def check_even_odd(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"

print("10 is", check_even_odd(10))
print("7 is", check_even_odd(7))

#Exercise 2 – Student result management
marks = [85, 32, 76, 90, 45]

def calculate_average(marks):
    if len(marks) == 0:
        return 0
    return sum(marks) / len(marks)

def count_passed(marks):
    count = 0

    for mark in marks:
        if mark >= 40:
            count += 1

    return count

def get_result(average):
    if average >= 40:
        return "Pass"
    return "Fail"

average = calculate_average(marks)
passed = count_passed(marks)
result = get_result(average)

print("Average:", average)
print("Passed students:", passed)
print("Final result:", result)