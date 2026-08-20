"""
sys Module (System-Specific Parameters)
The sys module exposes variables and functions that interact directly with the Python interpreter.
"""

import sys

# Access command-line arguments (sys.argv[0] is script name)
script_name = sys.argv[0]

# Inspect Python search path for modules
module_paths = sys.path
print(module_paths)

# Check Python version
python_version = sys.version
print(python_version)
# Exit a script with a status code (0 = success, non-zero = error)
#if not files:
   # sys.exit("No files found, stopping execution.")