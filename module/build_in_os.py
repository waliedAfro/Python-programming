"""
Python's Standard Library includes dozens of built-in modules ready to use out of the 
box without installing third-party packages.
"""

import os


# os Module (Operating System Interface)
# The os module lets Python interact directly with the underlying operating system.

# Get current working directory
current_dir = os.getcwd()

# List files and directories in current folder
files = os.listdir('.')

print(files)
# Create and remove directories
os.makedirs('data/raw', exist_ok=True)
os.rmdir('data/raw')

# Read environment variables
home_path = os.getenv('HOME', '/default/path')

# Join file paths in an OS-agnostic way (legacy approach)
full_path = os.path.join('data', 'processed', 'output.csv')