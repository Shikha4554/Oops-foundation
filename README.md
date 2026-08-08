# Oops Foundation

A working index of Python practice scripts covering Object-Oriented Programming and core language fundamentals. This is a learning repository — each file is a small, self-contained script written while practicing a specific concept, kept here as a running reference rather than a single application.

## Tech Stack

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

## Topics Covered

### OOP Pillars
- `Abstaction.py` – abstract classes and methods (`abc`, `ABC`, `@abstractmethod`)
- `Encaputlation.py` – private attributes, `@property`, getters/setters/deleters
- `inheritance.py` – single, multilevel, multiple, hierarchical and hybrid inheritance, MRO
- `polymorphism.py` – method overloading (default args, `*args`/`**kwargs`), overriding, duck typing, operator overloading (`__add__`, `__sub__`), dunder methods (`__getitem__`, `__setitem__`, `__len__`, `__str__`, `__repr__`)
- `oops1.py`–`oops5.py`, `oopspillers1.py` – additional class/object exercises (class vs instance attributes, class methods, static methods, instance counting, grading logic)
- `HasArelation.py` – "has-a" relationships (composition/aggregation)
- `constructer_chaining.py` – constructor chaining via `super()` and explicit parent class calls
- `Methodchaining.py` – method chaining by returning `self`

### Exceptions
- `Exception.py` – specific vs generic exception handling, `try`/`except`/`else`/`finally`, custom exceptions, assertions

### File Handling
- `file_handling.py` – read/write/append modes, `with` statement
- `csvfile_handling.py` – reading and writing CSV files (`csv` module), with `employee.csv` as sample data
- `jsonfile.py` – reading/writing JSON files (`json` module), with `student.json`/`demo.json` as sample data
- `bindata.py`, `byte_file.py` – binary file I/O and object serialization with `pickle`

### Iterators & Generators
- `iterator.py` – custom iteration with `iter()`/`next()`, generator functions, infinite generators, Fibonacci and palindrome generators
- `generator.py` – generator expressions vs list comprehensions and memory footprint (`sys.getsizeof`)

### Functional Programming
- `map_function.py` – `map()` with named and lambda functions
- `filter.py` – `filter()` for type checks, odd numbers, palindromes, primes
- `reduce.py` – `functools.reduce()` for products, max value, and combined use with `filter`
- `anonymous.py` – lambda expressions for common one-liners (odd/even, palindrome check, voter eligibility, etc.)

### Comprehensions & Strings
- `Comphresion.py` – list, set, and dictionary comprehensions, `zip()`
- `f_string.py` – f-string formatting with class instances

### Assignments
- `ass1.py`–`ass7.py` – standalone assignment scripts (some, like `ass2.py`/`week1.py`, are placeholders/empty)

### Sample Data Files
- `employee.csv`, `demo.json`, `student.json`, `student.txt`, `shu.txt` – input/output artifacts generated or consumed by the scripts above

## Getting Started

Each script is standalone and can be run directly:

```bash
python3 <script_name>.py
```

Some scripts prompt for input (`input()`) and/or read/write files relative to the script's working directory.
