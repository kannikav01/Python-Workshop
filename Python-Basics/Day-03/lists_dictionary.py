#Exercise 1 – Student marks analyser

marks = [85, 32, 76, 90, 45]

total = sum(marks)
average = total / len(marks)

highest = max(marks)
lowest = min(marks)

passed = 0

for mark in marks:
    if mark >= 40:
        passed += 1

print("Total marks:", total)
print("Average marks:", average)
print("Highest marks:", highest)
print("Lowest marks:", lowest)
print("Students passed:", passed)

#Exercise 2 – Word frequency counter

sentence = "python is easy and python is powerful"

words = sentence.lower().split()
counts = {}

for word in words:
    counts[word] = counts.get(word, 0) + 1

for word, count in counts.items():
    print(word + ":", count)