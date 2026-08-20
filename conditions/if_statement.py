"""
The `if` statement is used for decision-making in Python. It allows the execution of 
certain code only if a particular condition is met.
"""

### Basic Syntax
"""
if condition:
    statment 
"""

### `if` Statement
# The `if` statement checks a condition and executes the block of code inside it if the
#  condition is `True`.

z = 8

if z > 4 :
    print(" z is greater than 4")


### `else` Statement
#The `else` statement can be used to execute a block of code if the `if` condition is `False`.
x = 5 
if x > 10 :
    print("x greater than 10")
else:
    print("x is not greater than 10")


### `elif` Statement
#The `elif` (short for else if) statement allows you to check multiple conditions.
y= 0
if y > 10 :
    print("y greater than 10")
elif y== 0 :
    print("y equal zeroo")
else:
    print("y is not greater than 10")


## Nested `if` Statements
# You can nest `if` statements inside other `if` statements to check multiple conditions.

w = 15
if w > 10:
    print("w is greater than 10")
    if w > 20:
        print("w is also greater than 20")
    else:
        print("w is not greater than 20")

