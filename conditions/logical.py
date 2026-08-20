## Logical Operators
# You can combine multiple conditions using logical operators: `and`, `or`, and `not`.

### `and` Operator
# The `and` operator requires both conditions to be `True`.

x = 12 

if x > 10 and x < 20 :
    print("x value between 10 and 20")



### `or` Operator
#The `or` operator requires at least one of the conditions to be `True`.

y = 55 
if y < 10 or y > 20 :
    print("y is less than 10 or y greater than 20")


### `not` Operator
#The `not` operator inverts the boolean value of the condition.

w = 101 

if not w==10:
    print("w is not equal 10")
else :
    print("w is equal to 10")


## Using Comparison Operators
# Comparison operators are used to compare two values. They return `True` or `False`.

"""
Common Comparison Operators
- `==` : equal to
- `!=` : not equal to
- `>` : greater than
- `<` : less than
- `>=` : greater than or equal to
- `<=` : less than or equal to

"""

q = 10
if q == 10:
    print("q is equal to 10")
if q != 5:
    print("q is not equal to 5")
if q > 5:
    print("q is greater than 5")
if q < 20:
    print("q is less than 20")
if q >= 10:
    print("q is greater than or equal to 10")
if q <= 10:
    print("q is less than or equal to 10")
