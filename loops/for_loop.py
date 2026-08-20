"""
A for loop in Python iterates over a sequence (such as a list, tuple, string, or range) 
and executes a block of code for each item in that sequence.
"""
# Syntax
# for item isn equence:
    # Code to execute for each item


# Iterating Over a List
fruits = ["apple", "banana", "cherry"]

for fruit in fruits:
    print(fruit)


# Using range() for Repeating Code
# Prints 0 through 4 (stop index is excluded)
for i in range(10):
    print(i)

print('=============Custom range=====================')

# Custom range: range(start, stop, step)
for i in range(4,8,1):
    print(i)  # output 4 , 5 , 6, 7


print('===============Loop Control: break and continue===================')
# Loop Control: break and continue
#break: Exits the loop entirely.
#continue: Skips the rest of the current iteration and moves to the next.
# Demonstrating break

for num in range(10):
    if num == 5:
        break
    print(num)  # Prints 0 through 4

print('===============Demonstrating continue===================')

for num in range(5):
    if num == 2:
        continue
    print(num)  # Prints 0, 1, 3, 4


# Accessing Index and Value (enumerate)
# When you need both the index position and the item value, use enumerate().

colors = ["red", "green", "blue"]

for index , color in enumerate(colors):
    print(f"the index is : {index}  and color is : {color}")
