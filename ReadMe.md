# Python Tutorial — Main README

A structured, beginner-friendly Python tutorial covering the fundamental concepts needed to build a strong foundation in Python programming.

The tutorial is organized into independent modules, with each module focusing on a specific Python concept and providing practical examples.

---

## 📚 Tutorial Modules

### 1. Variables

Learn how Python stores and works with data using variables and basic data types.

**Topics covered:**

* Variables
* Variable assignment
* Basic data types
* Strings
* Numbers
* Booleans
* Type conversion
* Dynamic typing

**Files:**

```text
1. variables/
├── README.md
└── variable.py
```

---

### 2. Conditions

Learn how to make decisions in Python using conditional statements and logical operators.

**Topics covered:**

* `if`
* `elif`
* `else`
* Comparison operators
* Logical operators
* Combining conditions
* Practical application examples

**Files:**

```text
2. conditions/
├── if_statement.py
├── logical.py
└── application.py
```

---

### 3. Loops

Learn how to repeat operations using Python loops and understand event-driven loops.

**Topics covered:**

* `for` loops
* `while` loops
* Loop control
* Iteration
* Event-driven programming concepts

**Files:**

```text
3. loops/
├── for_loop.py
├── while_loop.py
└── event_driven_loop.py
```

> Note: `event_driven_loop.pay` is assumed to be a typo and should be `event_driven_loop.py`.

---

### 4. Functions

Learn how to organize reusable logic using Python functions.

**Topics covered:**

* Defining functions
* Parameters
* Arguments
* Return values
* Default arguments
* Built-in functions
* Function reusability

**Files:**

```text
4. functions/
├── README.md
├── functions.py
└── build_in.py
```

> Note: `build_in.py` could optionally be renamed to `built_in.py` for clearer naming.

---

### 5. Collections

Learn how Python stores and manages groups of values using its built-in collection types.

**Topics covered:**

* Lists
* Dictionaries
* Tuples
* Sets
* Adding and removing elements
* Iterating over collections
* Accessing collection elements
* Collection operations

**Files:**

```text
5. collections/
├── README.md
├── list.py
├── dictionary.py
├── tuple.py
└── set.py
```

---

### 6. Error Handling

Learn how to handle errors and unexpected situations safely in Python applications.

**Topics covered:**

* Exceptions
* `try`
* `except`
* `else`
* `finally`
* Raising exceptions
* Custom exceptions
* Exception handling best practices

**Files:**

```text
6. error_handling/
├── README.md
├── exception_handling.py
└── custom_exception_handling.py
```

---

### 7. Modules

Learn how Python modules allow you to organize, reuse, and structure application code.

**Topics covered:**

* Python modules
* Importing modules
* Creating custom modules
* Built-in modules
* Third-party packages
* `math`
* `datetime`
* `json`
* `os`
* `pathlib`
* `sys`
* `openpyxl`

**Files:**

```text
7. module/
├── README.md
├── math_helper.py
├── main.py
├── build_in_datetime.py
├── build_in_json.py
├── build_in_os.py
├── build_in_pathlib.py
├── build_in_sys.py
└── third_party_openpyxl.py
```

The `math_helper.py` and `main.py` examples demonstrate how to create and consume a custom Python module.

The `third_party_openpyxl.py` example demonstrates how Python applications can use external packages.

---

### 8. Object-Oriented Programming

Learn the fundamentals of Object-Oriented Programming (OOP) in Python.

**Topics covered:**

* Classes
* Objects
* Attributes
* Methods
* Constructors
* Encapsulation
* Object-oriented design fundamentals

**Files:**

```text
8. oop/
├── README.md
└── person.py
```

The `person.py` example introduces OOP concepts using a simple `Person` class.

---

## 🗂️ Complete Project Structure

```text
python-tutorial/
│
├── 1. variables/
│   ├── README.md
│   └── variable.py
│
├── 2. conditions/
│   ├── if_statement.py
│   ├── logical.py
│   └── application.py
│
├── 3. loops/
│   ├── for_loop.py
│   ├── while_loop.py
│   └── event_driven_loop.py
│
├── 4. functions/
│   ├── README.md
│   ├── functions.py
│   └── built_in.py
│
├── 5. collections/
│   ├── README.md
│   ├── list.py
│   ├── dictionary.py
│   ├── tuple.py
│   └── set.py
│
├── 6. error_handling/
│   ├── README.md
│   ├── exception_handling.py
│   └── custom_exception_handling.py
│
├── 7. module/
│   ├── README.md
│   ├── math_helper.py
│   ├── main.py
│   ├── built_in_datetime.py
│   ├── built_in_json.py
│   ├── built_in_os.py
│   ├── built_in_pathlib.py
│   ├── built_in_sys.py
│   └── third_party_openpyxl.py
│
├── 8. oop/
│   ├── README.md
│   └── person.py
│
└── README.md
```

---

## 🎯 Learning Path

The modules are intentionally arranged from basic to more advanced concepts:

```text
Variables
    ↓
Conditions
    ↓
Loops
    ↓
Functions
    ↓
Collections
    ↓
Error Handling
    ↓
Modules
    ↓
Object-Oriented Programming
```

A recommended learning sequence is:

1. Start with **Variables** to understand Python data.
2. Continue with **Conditions** to learn decision-making.
3. Learn **Loops** to perform repetitive operations.
4. Learn **Functions** to organize reusable code.
5. Study **Collections** to work with groups of data.
6. Learn **Error Handling** to build more reliable applications.
7. Study **Modules** to organize and reuse code.
8. Finish with **OOP** to understand class-based application design.

---

## ⚙️ Requirements

Make sure Python is installed on your machine.

Check the installed version:

```bash
python --version
```

or:

```bash
python3 --version
```

Python 3.10+ is recommended for following the examples.

---

## ▶️ Running the Examples

Navigate to the required module and run the Python file.

For example:

```bash
cd "1. variables"
python variable.py
```

Another example:

```bash
cd "2. conditions"
python if_statement.py
```

For the modules example:

```bash
cd "7. module"
python main.py
```

---

## 📦 Installing Third-Party Dependencies

Most examples use Python's standard library and require no additional packages.

The `third_party_openpyxl.py` example uses `openpyxl`.

Install it with:

```bash
pip install openpyxl
```

Or:

```bash
python -m pip install openpyxl
```

---

## 🧠 What You Will Learn

After completing these modules, you should have a solid understanding of:

* Python variables and data types
* Conditional statements
* Logical operators
* Loops and iteration
* Functions
* Built-in functions
* Lists
* Dictionaries
* Tuples
* Sets
* Exception handling
* Custom exceptions
* Python modules
* Standard library modules
* Third-party packages
* Classes and objects
* Basic OOP principles

---

## 🚀 What's Next?

Once these fundamentals are comfortable, the next step can be moving toward more practical Python development topics such as:

* File handling
* Virtual environments
* Type hints
* Decorators
* Iterators and generators
* Context managers
* Unit testing
* Logging
* REST APIs
* FastAPI
* Flask
* Database integration
* Async programming
* Python project structure
* Package management
* Clean architecture

---

## 🤝 Purpose

This repository is designed as a practical learning reference rather than a collection of isolated code snippets.

Each module focuses on one core Python concept and provides executable examples that can be modified and experimented with.

The best way to learn is to **run the examples, change the code, break it, and understand why it works.**

---

## ⭐ Contributing

If you find an issue or have an improvement, feel free to open an issue or submit a pull request.

---

## 📄 License

This project is intended for educational purposes.
