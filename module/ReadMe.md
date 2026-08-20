Exploring Built-in and Third-Party Modules
Python comes with a large standard library of built-in modules, and millions more available via PyPI using pip.

Type,           Module Example,         Example Usage
--------------------------------------------------------------------------------------------------------------
Built-in,       math,                   import math; math.sqrt(16)
Built-in,       random,                 import random; random.randint(1, 10)"
Built-in,       datetime,               from datetime import datetime; datetime.now()
Third-Party,    requests,               import requests; requests.get('[https://api.github.com](https://api.
                                        github.com)')


Modules vs. Packages
Module: A single Python file (file.py).

Package: A directory containing multiple modules and an __init__.py file (which tells Python to treat the folder as a package).

my_package/
│── __init__.py
│── module_a.py
└── module_b.py

Import from a package like this:
from my_package.module_a import my_function



Build in Module
================
Python's Standard Library includes dozens of built-in modules ready to use out of the box without installing third-party packages.

Key Built-in Modules Overview

Module,         | Core Purpose,                 |Typical Use Case
----------------------------------------------------------------------------------------------------------------
os,             | Operating system              |interface,"Interacting with files, directories, and 
                |                               |environment variables"
----------------------------------------------------------------------------------------------------------------
sys,            | Python interpreter control,   |Accessing command-line arguments and interpreter settings
----------------------------------------------------------------------------------------------------------------
pathlib,        | Modern file path handling,    |Object-oriented, cross-platform path manipulation"
----------------------------------------------------------------------------------------------------------------
math & random,  | Numerical operations,         |Mathematical calculations, random sampling, and generation"
----------------------------------------------------------------------------------------------------------------
datetime,       | Date and time manipulation,   |Parsing dates, calculating time deltas, and formatting 
                |                               |     timestamps"
----------------------------------------------------------------------------------------------------------------
json,           | Data serialization,           |Reading, writing, and parsing JSON strings or files"
----------------------------------------------------------------------------------------------------------------


Third-party modules 
=====================
    are libraries built by the Python community that expand what Python can do natively.
 They are installed via pip from the Python Package Index (PyPI).
 
 Popular Python Third-Party Modules

Category,           |Modules,                   |Core Use Case
----------------------------------------------------------------------------------------------------------------
Excel Automation,   |openpyxl, xlsxwriter,      |Reading, writing, and formatting .xlsx files"
----------------------------------------------------------------------------------------------------------------
Data Analysis,      |pandas, numpy,             |Manipulating tabular data and high-performance arrays
----------------------------------------------------------------------------------------------------------------
HTTP & APIs,        |requests,                  |httpx",Sending REST API requests and fetching web pages
----------------------------------------------------------------------------------------------------------------
Web Scraping,       |beautifulsoup4, scrapy,    |Extracting data from HTML and XML
----------------------------------------------------------------------------------------------------------------
Web Frameworks,     |fastapi, flask, django,    |Building web apps and backend REST services