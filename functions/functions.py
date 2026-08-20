"""
A function in Python is a reusable block of code that executes only when called.
 Functions help organize code into modular, readable, and testable components while preventing repetitive logic.
"""

# Defining a function
def greeting():
    print("Hello , Python world ")


#Positional & Default Parameters
def welcome(name , greeting="hello"): # Parameters allow you to pass data into a function. Default parameter values are used if no argument is provided during the call.
    return f"{greeting} , {name}"


# Keyword Arguments
# Pass arguments by explicitly naming parameters to improve clarity or ignore positional order.
def create_user(username, email, role="Member"):
    return {"user":username , "email":email , "role":role}


#Arbitrary Arguments (*args and **kwargs)

# *args: Accepts any number of extra positional arguments as a tuple.
# **kwargs: Accepts any number of extra keyword arguments as a dict.
def calculate_total(*args , **kwargs):
    total = sum(args)
    tax_rate = kwargs.get("tax")
    total = total + (total * tax_rate)
    return total


# Return Values & Scope
def get_min_max(numbers) : # Functions return None by default unless specified with a return statement. You can also return multiple values as a tuple.
    return min(numbers) , max(numbers)   # Returns a tuple


# Variable Scope (LEGB Rule)
count = 10  # Global variable

def update():     # Variables defined inside a function are local to that function and cannot be accessed outside.
    count = 5
    print(f"Local : {count}") # Local: 5




# Calling the function
greeting()

print(welcome("Murad" , "Welcome Mr."))

user = create_user(email="Faris" , username="faris@faris.com" , role="Admin")

total = calculate_total(3,4,5,7,10,tax=0.01)

# call Return Values & Scope
smallest, largest = get_min_max({13,5,8,14,30})
print(f"the smallest {smallest} , largest {largest} ")

# call Variable Scope (LEGB Rule)
update()
print("Global:", count)     # Global: 10


# Anonymous Functions (lambda)
# Lambda functions are small, one-line inline functions written without a formal def block.
# Syntax: lambda arguments: expression
square = lambda x: x ** 2
print(square(4))  # Output: 16

# Common use case: Sorting a list of tuples by a specific key
items = [("apple", 3), ("banana", 1), ("cherry", 2)]
items.sort(key=lambda item: item[1])
print(items)  # [('banana', 1), ('cherry', 2), ('apple', 3)]