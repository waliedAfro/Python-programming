**Python Variables: A Comprehensive Tutorial**

# What is a Variable?

In Python, a variable is a named reference to a value stored in memory. You can think of it as a label or a container that holds data which can be used and manipulated throughout your program.

Unlike many other programming languages, Python is dynamically typed – you don't need to declare the type of a variable before using it. The type is automatically determined based on the value you assign. Also, you don't need to reserve memory space explicitly; it happens automatically when you assign a value.

# Variable Naming Rules

When creating variable names, follow these rules:

Must start with a letter (a–z, A–Z) or an underscore (_).

The rest of the name can contain letters, digits, or underscores.

Names are case‑sensitive (age and Age are different).

Cannot use Python keywords (e.g., if, for, while, class).


# Conventions (recommended but not enforced):

Use lowercase letters with underscores between words (snake_case): my_variable, total_price.

Use meaningful names that describe the purpose of the variable.

# Assigning Values to Variables
The syntax is simple:

variable_name = value

The assignment operator = takes the value on the right and stores it in the variable on the left.

Example:

```python

age = 30
name = "Elwaied"
is_student = True

```
You can also assign multiple variables in one line:

```python

x, y, z = 10, 20, 30
a = b = c = 0   # all refer to the same value 0

```

# Numeric Types: Integers and Floats

**Integers (int)**

Integers are whole numbers, positive or negative, without a decimal point.

```python
age = 30
temperature = -5
x = 40
y = 3

```

**Floating‑Point Numbers (float)**

Floats are numbers with a decimal point (or in scientific notation).

```python

width = 20.50
distance = 30.59
pi = 3.1416

```

**Arithmetic Operations**

Python supports all standard mathematical operations:

Operation	                |Symbol     	        |Example
-------------------------------------------------------------------------------------------------
Addition	                |   +	                |   x + y
Subtraction	                |   -	                |   x - y
Multiplication	            |   *	                |   x * y
Division	                |   /               	|   x / y (always returns a float)
Floor Division	            |   //	                |x // y (integer division, discards remainder)
Modulus (remainder)	        |   %	                |   x % y
Exponentiation	            |   **	                |   y ** 2 (y squared)
Negation	                |   -	                |   -x

Example:

```python
sum_result = x + y           # addition
diff_result = x - y          # subtraction
div_result = x / y           # division → float
mod_result = x % y           # modulus (remainder)
power_result = y ** 2        # exponentiation (y to the power of 2)
floor_div = x // y           # floor division
```

Note: The result of / is always a float, even if the division yields a whole number. Use // if you need an integer result.

**Strings (str)**

Strings are sequences of characters, used to store text. You can enclose them in either single quotes (') or double quotes ("), as long as you use the same type at both ends.

```python
name = "Elwaied"
greeting = 'Hello, Python Developer'
multi_line = """This is a
multi-line string."""
```
# String Operations

Concatenation (joining strings) with +:

```python

greeting_name = greeting + " " + name
print(greeting_name)  # Hello, Python Developer Elwaied

```

Repetition with *:

echo = "Hi! " * 3
print(echo)  # Hi! Hi! Hi!

# Common String Methods

Strings come with many built‑in methods. Here are a few:

```python
name_upper = name.upper()          # "ELWAIED"
name_lower = name.lower()          # "elwaied"
name_len = len(name)               # 7 (number of characters)
first_char = name[0]               # "E"
last_char = name[-1]               # "d"
```

# Indexing and Slicing

Indexing allows you to access a single character using [index]. Indices start at 0 for the first character, and -1 for the last.

Slicing extracts a substring by specifying a range: [start:end] – includes start but excludes end.

```python
greeting = "Hello, Python Developer"
first_char = greeting[0]           # "H"
last_char = greeting[-1]           # "r"
substring = greeting[0:8]          # "Hello, P" (indices 0 to 7)
substring2 = greeting[7:]          # "Python Developer" (from index 7 to end)
substring3 = greeting[:5]          # "Hello" (from start to index 4)
```

**Booleans (bool)**

Booleans represent one of two values: True or False. They are often the result of comparisons or logical operations.

is_completed = True
has_degree = False

# Boolean (Logical) Operations

Python supports the standard logical operators:

and : True only if both operands are True

or : True if at least one operand is True

not : Reverses the boolean value

```python
and_result = is_completed and has_degree    # False (since has_degree is False)
or_result = is_completed or has_degree      # True
not_result = not is_completed               # False
```

You can also use comparison operators that yield booleans:

```python
is_adult = age >= 18
is_equal = (x == y)
```

# Dynamic Typing and Type Conversion

Because Python is dynamically typed, a variable can be reassigned to a value of a different type at any time:

```python

var = 42       # int
var = "Now a string"   # now it's a str
var = 3.14     # now it's a float

```

Sometimes you need to convert between types explicitly. Use built‑in functions like int(), float(), str(), bool():

```python

num_str = "123"
num_int = int(num_str)      # 123 as int
num_float = float(num_str)  # 123.0 as float
text = str(456)   
          # "456" as string
```
# Checking Variable Type

You can check the type of a variable using the type() function:

```python
print(type(age))        # <class 'int'>
print(type(width))      # <class 'float'>
print(type(name))       # <class 'str'>
print(type(is_completed)) # <class 'bool'>
```

**Summary**

Variables store data and are created by assignment.

No explicit declaration or type specification is needed.

Common types: int, float, str, bool.

Operations on numbers are straightforward (+, -, *, /, **, %, //).

Strings support concatenation, indexing, slicing, and many useful methods.

Booleans are used with logical operators (and, or, not) and comparisons.

Python’s dynamic typing gives you flexibility, but you should be mindful of type conversions when needed.

#### With these foundations, you can start storing and manipulating data effectively in your Python programs