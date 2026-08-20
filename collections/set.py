"""
A set in Python is an unordered collection of unique elements. Sets are mutable, highly performant for checking membership,
 and automatically eliminate duplicate values.
"""

# Creating a set (duplicates are automatically removed)
fruits = {"apple", "banana", "cherry", "apple"}
print(fruits)  # Output: {'apple', 'banana', 'cherry'}

# Creating an empty set (MUST use set(), as {} creates an empty dict)
empty_set = set()

# Converting a list with duplicates into a set of unique items
numbers = set([1, 2, 2, 3, 4, 4, 4])
print(numbers)  # Output: {1, 2, 3, 4}


# Adding and Removing Elements

colors = {"red" , "green" }
# Add a single item
colors.add("Blue")

# Remove an item (raises KeyError if item doesn't exist)
colors.remove("green")

# Discard an item (safe: does NOT raise an error if item is missing)
colors.discard("yellow")


# Checking Membership (in)
# Checking if an item exists in a set runs in $O(1)$ constant time, making it much 
# faster than searching a list.

valid_users = {"walied", "faris", "murad"}

if "murad" in valid_users:
    print("Access granted!")


# Mathematical Set Operations
# Sets make set theory operations simple using either built-in methods or operators.

set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}

# 1. Union: Elements in either set
print(set_a | set_b)          # {1, 2, 3, 4, 5, 6}
print(set_a.union(set_b))

print("=====Intersection: Elements in both sets======")
# 2. Intersection: Elements in both sets
print(set_a & set_b)          # {3, 4}
print(set_a.intersection(set_b))

print("=====Difference: Elements in both sets======")
# 3. Difference: Elements in set_a but not set_b
print(set_b - set_a )          # {5, 6}
print(set_a.difference(set_b))  #{1,2}

print("=====Symmetric Difference: Elements in both sets======")
# 4. Symmetric Difference: Elements in either set, but NOT both
print( set_b ^ set_a )          # {1, 2, 5, 6}
print(set_a.symmetric_difference(set_b))