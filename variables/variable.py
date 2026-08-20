
# please go through ReadMe.md file first 

age = 30
name = "Elwaied"
is_student = True

# inline 
x, y, z = 10, 20, 30
a = b = c = 0   # all refer to the same value 0

# integer number 
age = 30
temperature = -5
x = 40
y = 3

# Floating‑Point Numbers (float)
width = 20.50
distance = 30.59
pi = 3.1416

# Python supports all standard mathematical operations:
sum_result = x + y           # addition
diff_result = x - y          # subtraction
div_result = x / y           # division → float
mod_result = x % y           # modulus (remainder)
power_result = y ** 2        # exponentiation (y to the power of 2)
floor_div = x // y           # floor division


# Strings 
name = "Elwaied"
greeting = 'Hello, Python Developer'
multi_line = """This is a
multi-line string."""

# String Operations
greeting_name = greeting + " " + name
print(greeting_name)  # Hello, Python Developer Elwaied


#Repetition with *:
echo = "Hi! " * 3
print(echo)  # Hi! Hi! Hi!

#command methods
name_upper = name.upper()          # "ELWAIED"
name_lower = name.lower()          # "elwaied"
name_len = len(name)               # 7 (number of characters)
first_char = name[0]               # "E"
last_char = name[-1] 


greeting = "Hello, Python Developer"
first_char = greeting[0]           # "H"
last_char = greeting[-1]           # "r"
substring = greeting[0:8]          # "Hello, P" (indices 0 to 7)
substring2 = greeting[7:]          # "Python Developer" (from index 7 to end)
substring3 = greeting[:5]          # "Hello" (from start to index 4)

# Booleans (bool)

is_completed = True
has_degree = False

# Checking Variable Type
print(type(age))        # <class 'int'>
print(type(width))      # <class 'float'>
print(type(name))       # <class 'str'>
print(type(is_completed)) # <class 'bool'>