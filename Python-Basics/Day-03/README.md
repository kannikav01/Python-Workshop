
# Day 03 - Python Lists and Dictionaries

## 1. Python Lists

A list is a collection of multiple items stored in a single variable. Lists are ordered, changeable (mutable), and allow duplicate values.

Example:
```python
fruits = ["apple", "banana", "orange"]

print(fruits)
print(fruits[0])
```

### Common List Methods

- `append()` – Adds an item to the end of the list.
- `insert()` – Adds an item at a specific position.
- `remove()` – Removes a particular item.
- `pop()` – Removes an item using its index.
- `sort()` – Sorts the list.
- `reverse()` – Reverses the list.
- `len()` – Returns the number of items.

## 2. Python Dictionaries

A dictionary is a collection of data stored in key-value pairs. Dictionaries are ordered, changeable, and do not allow duplicate keys.

Example:
```python
student = {
    "name": "Kannika",
    "age": 21,
    "course": "ECE"
}

print(student)
print(student["name"])
```

### Common Dictionary Methods

- `keys()` – Returns all keys.
- `values()` – Returns all values.
- `items()` – Returns key-value pairs.
- `get()` – Retrieves the value of a specified key.
- `update()` – Updates or adds dictionary items.
- `pop()` – Removes an item using its key.

## 3. Difference Between Lists and Dictionaries

| Lists | Dictionaries |
|---|---|
| Store elements in order. | Store data as key-value pairs. |
| Access elements using indexes. | Access values using keys. |
| Written using square brackets `[]`. | Written using curly braces `{}`. |
| Allow duplicate elements. | Keys must be unique. |

## 4. Exercises

### Exercise 1: Working with Lists
Practised creating a list, accessing elements, adding new items, removing items, and displaying the updated list.

### Exercise 2: Working with Dictionaries
Practised creating a dictionary, accessing values using keys, adding new key-value pairs, updating values, and removing items.

## 5. How to Run the Python File

1. Open the project folder in VS Code.
2. Open the terminal.
3. Navigate to the Day-03 folder.
4. Run the Python file using:

```bash
py lists_dictionaries.py
```

Alternatively:

```bash
python lists_dictionaries.py
```

## Key Learnings

- Understanding Python lists and dictionaries.
- Accessing and modifying list elements.
- Using common list methods.
- Understanding key-value pairs.
- Adding, updating, and deleting dictionary items.
- Understanding the differences between lists and dictionaries.
