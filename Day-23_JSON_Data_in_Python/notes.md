# Day 23 -- JSON Data in Python

## Learning goals

By the end of this day, you should understand JSON structure, the
difference between Python dictionaries and JSON, how to convert data
between Python and JSON, how to read and write JSON files, and how to
build a JSON-based Employee Management System.

## 1. What is JSON?

JSON stands for **JavaScript Object Notation**. It is a text format used
to store and exchange structured data. Although its name comes from
JavaScript, JSON is language-independent and is widely used by Python
applications, APIs, and web services.

Example:

``` json
{
    "Employee_ID": 101,
    "Name": "Arsalan",
    "Department": "IT",
    "Salary": 46000
}
```

JSON is human-readable and represents data using objects, arrays,
strings, numbers, Booleans, and `null`.

## 2. JSON objects, arrays, keys and values

A JSON object uses curly braces `{}` and contains key-value pairs.

``` json
{
    "Name": "Arsalan",
    "Age": 24
}
```

-   `"Name"` and `"Age"` are keys.
-   `"Arsalan"` and `24` are values.
-   Keys must be strings enclosed in double quotes.

A JSON array uses square brackets `[]` and stores an ordered collection
of values.

``` json
[
    {"Employee_ID": 101, "Name": "Arsalan"},
    {"Employee_ID": 102, "Name": "Rahul"}
]
```

An array can contain objects, numbers, strings, or other arrays.

## 3. Python data types and their JSON equivalents

  Python             JSON
  ------------------ ------------------
  `dict`             object
  `list`             array
  `str`              string
  `int` / `float`    number
  `True` / `False`   `true` / `false`
  `None`             `null`

JSON uses lowercase `true`, `false`, and `null`. Python uses `True`,
`False`, and `None`.

## 4. Python dictionary vs JSON

A Python dictionary is a Python data structure that can be used directly
in code. JSON is a text-based data format.

Python dictionary:

``` python
employee = {
    "Employee_ID": 101,
    "Name": "Arsalan",
    "Active": True
}
```

Equivalent JSON:

``` json
{
    "Employee_ID": 101,
    "Name": "Arsalan",
    "Active": true
}
```

A dictionary is not itself a JSON string. It must be converted when JSON
text is needed.

## 5. Importing the JSON module

Python includes the `json` module, so no separate installation is
needed.

``` python
import json
```

The four essential functions are:

  Function         Purpose
  ---------------- -----------------------------
  `json.dumps()`   Python object → JSON string
  `json.loads()`   JSON string → Python object
  `json.dump()`    Python object → JSON file
  `json.load()`    JSON file → Python object

Remember the difference: `s` in `dumps` and `loads` refers to a string.

## 6. `json.dumps()` -- Python object to JSON string

``` python
import json

employee = {
    "Employee_ID": 101,
    "Name": "Arsalan",
    "Salary": 46000
}

json_data = json.dumps(employee, indent=4)
print(json_data)
print(type(json_data))
```

-   `dumps()` converts a Python object into a JSON-formatted string.
-   `indent=4` makes the JSON string easier to read.
-   The result is a Python `str`.

## 7. `json.loads()` -- JSON string to Python object

``` python
import json

json_data = '{"Employee_ID": 101, "Name": "Arsalan"}'

employee = json.loads(json_data)

print(employee)
print(type(employee))
print(employee["Name"])
```

-   `loads()` parses a JSON string.
-   A JSON object becomes a Python dictionary.
-   A JSON array becomes a Python list.

## 8. `json.dump()` -- Python object to JSON file

``` python
import json

employee = {
    "Employee_ID": 101,
    "Name": "Arsalan",
    "Salary": 46000
}

with open("employee.json", "w", encoding="utf-8") as file:
    json.dump(employee, file, indent=4)
```

-   `dump()` writes the Python object directly into an open file.
-   Mode `w` creates the file or replaces its existing content.
-   `indent=4` formats the JSON file neatly.
-   `with open(...)` closes the file automatically.

## 9. `json.load()` -- JSON file to Python object

``` python
import json

with open("employee.json", "r", encoding="utf-8") as file:
    employee = json.load(file)

print(employee)
print(employee["Name"])
```

-   `load()` reads and parses JSON content from a file.
-   A JSON object is returned as a Python dictionary.
-   A JSON array is returned as a Python list.

## 10. Reading a list of employee records

A JSON file can store multiple employee dictionaries inside an array.

``` json
[
    {
        "Employee_ID": 101,
        "Name": "Arsalan",
        "Department": "IT",
        "Salary": 46000
    },
    {
        "Employee_ID": 102,
        "Name": "Rahul",
        "Department": "HR",
        "Salary": 38000
    }
]
```

Read it with `json.load()`:

``` python
with open("employees.json", "r", encoding="utf-8") as file:
    employees = json.load(file)

for employee in employees:
    print(employee["Name"])
```

Here, `employees` is a list, and each `employee` is a dictionary.

## 11. Adding a record to JSON data

A typical process is:

1.  Load the JSON array using `json.load()`.
2.  Check whether the Employee ID already exists.
3.  Create a new employee dictionary.
4.  Append it to the list.
5.  Save the complete list using `json.dump()`.

``` python
new_employee = {
    "Employee_ID": 103,
    "Name": "Sameer",
    "Department": "Finance",
    "Salary": 40000
}

employees.append(new_employee)

with open("employees.json", "w", encoding="utf-8") as file:
    json.dump(employees, file, indent=4)
```

Opening the file with `w` replaces its old content, so writing the
complete updated list is important.

## 12. Updating a record

Load the list, find the employee, update a dictionary value, and write
the full list back.

``` python
for employee in employees:
    if employee["Employee_ID"] == 101:
        employee["Salary"] = 48000
        break

with open("employees.json", "w", encoding="utf-8") as file:
    json.dump(employees, file, indent=4)
```

The change is first made in memory. It becomes permanent in the file
only after writing the updated list.

## 13. Deleting a record

A safe approach is to build a new list containing all records except the
one to delete.

``` python
updated_employees = []

for employee in employees:
    if employee["Employee_ID"] != 102:
        updated_employees.append(employee)

with open("employees.json", "w", encoding="utf-8") as file:
    json.dump(updated_employees, file, indent=4)
```

The `!=` operator means "not equal to". The matching employee is
skipped; all other employees are kept.

Avoid removing elements from a list while iterating over that same list,
because changing the list during iteration can cause records to be
skipped.

## 14. Exception handling with JSON

### `FileNotFoundError`

Raised when the requested file does not exist.

### `json.JSONDecodeError`

Raised when the file contains invalid or malformed JSON.

Example:

``` python
import json

try:
    with open("employees.json", "r", encoding="utf-8") as file:
        employees = json.load(file)

except FileNotFoundError:
    print("File not found!")

except json.JSONDecodeError:
    print("Invalid JSON data!")
```

Other useful errors include:

-   `PermissionError`: access to the file is denied.
-   `ValueError`: for example, converting invalid user input to an
    integer.

## 15. Employee Management System -- JSON mini-project

The Day 23 project is a menu-driven Employee Management System that
stores records in a JSON file.

Menu:

1.  Display All Employees
2.  Search Employee
3.  Add Employee
4.  Update Employee
    -   Update Name
    -   Update Department
    -   Update Salary
5.  Delete Employee
6.  Department-wise Summary
7.  Exit

### Class structure

``` python
class EmployeeManagementSystem:

    def __init__(self, file_path):
        self.file_path = file_path
```

-   `__init__()` initializes the object.
-   `self.file_path` stores the JSON file path.
-   Other methods can access the path through `self.file_path`.

### `read_emp_data()`

Responsibilities:

-   Open the JSON file in read mode.
-   Use `json.load()` to get the employee list.
-   Handle `FileNotFoundError` and `json.JSONDecodeError`.
-   Return the employee list, or `None` if reading fails.

### `get_emp_data()`

Responsibilities:

-   Call `read_emp_data()`.
-   Ask the user for an Employee ID.
-   Search for that ID.
-   Return `(employees, emp_id)` when found.
-   Return `(None, None)` when the file cannot be read or the ID is not
    found.

This shared method avoids repeating employee-ID lookup logic in methods
such as search, update, and delete.

### `save_emp_data(employees)`

Responsibilities:

-   Open the JSON file in write mode.
-   Use `json.dump(employees, file, indent=4)`.
-   Handle permission errors.

### Nested functions for updating employee fields

The project uses an `update_emp_data()` method containing three nested
functions:

-   `update_name()`
-   `update_department()`
-   `update_salary()`

The outer method obtains the employee list and ID, then returns the
nested functions:

``` python
return update_name, update_department, update_salary
```

The caller unpacks them:

``` python
update_name, update_department, update_salary = self.update_emp_data()
```

The nested functions can access variables from the enclosing function,
such as `employees` and `emp_id`. This is an example of a **closure**.

The update submenu can call the selected function repeatedly, allowing
multiple fields of the same employee to be updated without asking for
the Employee ID again.

### Department-wise summary

For a selected department, the project calculates:

-   Total employees.
-   Total salary.
-   Average salary.
-   Highest salary.
-   Lowest salary.

The project builds a list of employees belonging to the selected
department. If that list is empty, it reports that the department was
not found and returns before calculating the average.

The highest and lowest salaries can be found using nested loops. For
each salary, count how many other salaries it is greater than or equal
to, and how many it is less than or equal to. If it meets the comparison
against every other salary, it is the maximum or minimum. Using `>=` and
`<=` also handles tied salary values.

## 16. Important reminders

-   `dumps()` and `loads()` work with JSON strings.
-   `dump()` and `load()` work with file objects.
-   JSON object → Python dictionary.
-   JSON array → Python list.
-   Use double quotes for JSON strings and keys.
-   Python `True`, `False`, and `None` are represented in JSON as
    `true`, `false`, and `null`.
-   When updating or deleting JSON records, load the data, modify it in
    memory, and write the complete updated list back.
-   Check for an empty list before calculating an average.
-   Handle missing files and invalid JSON.
-   Validate user input before converting it or saving it.
