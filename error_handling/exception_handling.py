"""
Error handling in Python allows your program to deal with unexpected runtime errors
 (exceptions) gracefully without crashing. By anticipating potential failures—such as missing files, 
 invalid user inputs, or division by zero—you can write robust, fault-tolerant code.
"""

# The try...except Block
# The fundamental structure for handling errors in Python is the try...except statement:

# try: Wraps the block of code that might raise an exception.

# except: Executes if a specific exception occurs.

try:
    result = 10 / 0
except ZeroDivisionError:
    print("Error: You cannot divide by zero!")



# Handling Specific vs. Multiple Exceptions
# It is best practice to catch specific exceptions rather than using a broad except: 
# statement, which can hide unintended bugs.


# 1. Multiple except Blocks

try:
    number = int(input("Enter a number: "))
    result = 10 / number
except ValueError:
    print("Error: That was not a valid integer.")
except ZeroDivisionError:
    print("Error: Cannot divide by zero.")


# 2. Catching Multiple Exception Types Together
try:
    file = open("data.txt")
    data = int(file.read())
except (FileNotFoundError, ValueError) as error:
    print(f"An error occurred: {error}")


# The Complete Exception Structure (else & finally)
# Python provides two additional optional blocks: else and finally.

try:
    # Code to attempt
    num = int(input("Enter a positive number: "))
    result = 100 / num
except ValueError:
    # Runs ONLY if a ValueError occurs
    print("Invalid input! Please enter digits only.")
except ZeroDivisionError:
    # Runs ONLY if num is 0
    print("Zero is not allowed.")
else:
    # Runs ONLY if NO exceptions occurred in the try block
    print(f"Success! The result is {result}")
finally:
    # Runs ALWAYS, whether an exception occurred or not
    # Ideal for cleanup tasks (closing files, releasing locks, terminating DB connections)
    print("Execution complete.")


# Raising Exceptions (raise)
# You can deliberately trigger exceptions using the raise keyword when specific business logic rules are violated.
def set_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative.")
    print(f"Age set to {age}")

try:
    set_age(-5)
except ValueError as e:
    print(f"Validation failed: {e}")


