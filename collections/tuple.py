
"""
A tuple in Python is an ordered, immutable (unchangeable) collection of items.
Defined using parentheses (), tuples allow duplicate values and can hold mixed data types.
Because they cannot be modified after creation,
tuples are lighter on memory and faster than lists.
"""

# Creating tuples
from collections import namedtuple


coordinates = (10, 20)
mixed_tuple = ("apple", 42, 3.14, True)

# Single-element tuple (requires a trailing comma)
single_item = ("hello",)  # Without comma, Python treats it as a string

# Accessing items (0-indexed)
print(coordinates[0])   # 10
print(coordinates[-1])  # 20 (last item)

# Slicing works just like lists
letters = ("a", "b", "c", "d", "e")
print(letters[1:4])     # ('b', 'c', 'd')


point = (3, 5)
# point[0] = 10  # Raises TypeError: 'tuple' object does not support item assignment

# Workaround: Convert to list, modify, convert back to tuple
my_list = list(point)
my_list[0] = 10
point = tuple(my_list)


numbers = (1, 2, 3, 2, 4, 2)

print(numbers.count(2))  # Output: 3 (counts occurrences of 2)
print(numbers.index(4))  # Output: 4 (returns first index of 4)

# Basic unpacking
person = ("Faris", 25, "Developer")
name, age, job = person


# Extended unpacking using *
numbers = (1, 2, 3, 4, 5)
first, *middle, last = numbers
print(first)   # 1
print(middle)  # [2, 3, 4]
print(last)    # 5

# Named Tuples (collections.namedtuple)
#Assign names to each position for readable, self-documenting code without writing a full class.

Point = namedtuple("Point", ["x", "y"])
p = Point(x=10, y=20)

print(p.x, p.y)  # 10 20
