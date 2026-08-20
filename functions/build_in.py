"""
Python includes dozens of built-in functions available without importing any libraries. 
Here are some of the most essential built-in functions organized by primary utility.
"""

# Data Transformation & Math
# 1. len(), sum(), min(), max()
# Compute aggregated metrics over iterables like lists, tuples, or sets.

numbers = [12, 45, 2, 89, 34]

print(len(numbers))  # 5 (number of items)
print(sum(numbers))  # 182 (total sum)
print(min(numbers))  # 2 (smallest value)
print(max(numbers))  # 89 (largest value)


# 2. abs(), round(), pow()
# Standard numeric and mathematical transformations.

print(abs(-15.5))     # 15.5 (absolute value)
print(round(3.14159, 2)) # 3.14 (rounds to 2 decimal places)
print(pow(2, 3))      # 8 (2 raised to the power of 3, same as 2**3)


# 3. type() and isinstance()
# Check and inspect data types at runtime.

val = 42

print(type(val))                  # <class 'int'>
print(isinstance(val, int))       # True (checks if val is an instance of int)
print(isinstance(val, (int, float))) # True (checks if val matches any type in tuple)

# Sequence Operations & Iteration

# 1. range()
# Generates an immutable sequence of numbers. Commonly used in for loops.
# Syntax: range(start, stop, step)
for i in range(1, 10, 2):
    print(i)  # Prints 1, 3, 5, 7, 9


# 2. sorted()
# Returns a new sorted list from any iterable without modifying the original.

scores = [88, 92, 75, 99]

sorted_scores = sorted(scores, reverse=True)
print(sorted_scores)  # [99, 92, 88, 75]
print(scores)         # [88, 92, 75, 99] (original remains unchanged)


# 3. enumerate()
# Tracks both the index and value when looping over a sequence.
tasks = ["Write code", "Test", "Deploy"]

for index, task in enumerate(tasks, start=1):
    print(f"{index}. {task}")

# Output:
# 1. Write code
# 2. Test
# 3. Deploy


# 4. zip()
# Pairs up elements from two or more iterables in parallel.
names = ["Murad", "Sara", "Walied"]
ages = [25, 30, 35]

for name, age in zip(names, ages):
    print(f"{name} is {age} years old.")

# Higher-Order & Boolean Utilities
# 1. all() and any()
# Evaluate boolean conditions across an entire iterable.
checks = [True, True, False]

print(any(checks))  # True (at least one item is True)
print(all(checks))  # False (not all items are True)

# Example: Check if all numbers are positive
nums = [5, 10, 15]
print(all(n > 0 for n in nums))  # True


# 2. map() and filter()
# Apply a function or condition across sequence elements.
nums = [1, 2, 3, 4, 5]

# map(): Transforms each element
doubled = list(map(lambda x: x * 2, nums))  # [2, 4, 6, 8, 10]

# filter(): Keeps elements that meet a condition
evens = list(filter(lambda x: x % 2 == 0, nums))  # [2, 4]