"""
A  dictionary in Python is an ordered collection of key-value pairs. Dictionaries are mutable,
highly performant, and allow key-based retrieval in $O(1)$ constant time.
Keys must be unique and immutable (strings, numbers, tuples),
while values can be any data type.
"""

# Creating & Accessing Dictionaries
from collections import defaultdict


user = {
    "name": "Alice",
    "age": 30,
    "skills": ["Python", "SQL"]
}

# Accessing values
print(user["name"])  # 'Alice' (raises KeyError if key doesn't exist)

# Safe access with .get() (returns None or a default value if missing)
print(user.get("role"))             # None
print(user.get("role", "Guest"))    # 'Guest' is default value


# Adding, Modifying, and Removing Items
profile = {"username": "coder123"}

# Add or update
profile["email"] = "coder@example.com"  # Adds new key-value pair
profile["username"] = "dev_coder"       # Updates existing key

# Update multiple items at once
profile.update({"age": 28, "city": "Doha"})


# Removing items
email = profile.pop("email")   # Removes key and returns value ('coder@example.com')
del profile["age"]             # Removes key directly
profile.clear()                # Empties the entire dictionary

#Iterating Over Dictionaries
stock = {"apples": 10, "bananas": 5, "oranges": 8}

# Iterate through keys
for fruit in stock.keys():
    print(fruit)

# Iterate through values
for count in stock.values():
    print(count)

# Iterate through key-value pairs (most common)
for fruit, count in stock.items():
    print(f"{fruit}: {count}")

# Dictionary Comprehensions
# Create a mapping of numbers to their squares
squares = {x: x**2 for x in range(1, 6)}
print(squares)  # {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

# Grouping items without checking 'if key in dict'
grouped = defaultdict(list)
grouped["fruits"].append("apple")  # Creates key 'fruits' with default [] then appends
print(grouped)  # defaultdict(<class 'list'>, {'fruits': ['apple']})