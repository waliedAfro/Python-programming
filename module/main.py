# 2. Import and Use the Module
# In the same directory, create a main execution file (e.g., main.py) and use one of the import styles below:

import math_helpers  # will import all Attributes
# import math_helpers as mh   # we can use mh instead of using full name of module
from math_helpers import  square  # Import Specific Attributes



print(math_helpers.add(5, 3))       # Output: 8
print(math_helpers.PI)             # Output: 3.14159

print(square(4)) # output 16  -> no need to add module name before square 