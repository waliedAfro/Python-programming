"""
A list in Python is an ordered, mutable (changeable) collection of items.
Lists allow duplicate values, can contain mixed data types,
and are defined using square brackets [].
"""

# Creating lists
fruits = ["apple", "banana", "cherry"]
mixed = [42, "hello", 3.14, True]

# Accessing items (0-indexed)
print(fruits[0])   # 'apple' (first item)
print(fruits[-1])  # 'cherry' (last item)

# Slicing: list[start:stop:step]
numbers = [0, 1, 2, 3, 4, 5]
print(numbers[1:4])  # [1, 2, 3] (stop index is excluded)
print(numbers[::2])  # [0, 2, 4] (step by 2)

colors = ["red", "green"]

colors.append("blue")       # Adds 'blue' to the end
colors.insert(1, "yellow")  # Inserts 'yellow' at index 1
colors.extend(["pink", "purple"])  # Appends multiple items from another iterable

colors.remove("yellow")  # Removes first occurrence of 'yellow'
popped = colors.pop(0)   # Removes and returns item at index 0 ('red')
colors.clear()

nums = [4, 1, 3, 2]

nums.sort()               # Sorts list in-place -> [1, 2, 3, 4]
nums.sort(reverse=True)   # Sorts descending -> [4, 3, 2, 1]

# Without altering the original list:
sorted_nums = sorted([4, 1, 3, 2])

# Syntax: [expression for item in iterable if condition]

# Squares of even numbers from 0 to 9
squares = [x**2 for x in range(10) if x % 2 == 0]
print(squares)  # [0, 4, 16, 36, 64]
