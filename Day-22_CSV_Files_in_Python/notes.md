# Day 22 -- CSV Files in Python

## Learning goals

By the end of this day, you should understand how to work with CSV files
in Python, read and write employee records, search and update records,
and build a menu-driven Employee Management System (EMS).

## 1. What is a CSV file?

CSV means **Comma-Separated Values**. It is a plain-text file used to
store tabular data. Each line usually represents one record, and commas
separate the values.

Example (`employees.csv`):

``` csv
Employee_ID,Name,Department,Salary
101,Arsalan,IT,46000
102,Rahul,HR,38000
103,Sameer,Finance,40000
```

The first row is commonly the header row. It describes the columns.

## 2. The `csv` module

Python provides a built-in module named `csv`. Import it before using
CSV functions:

``` python
import csv
```

Always use `newline=''` when opening CSV files for reading or writing.
It helps the CSV module handle line endings correctly.

For text data, specifying `encoding='utf-8-sig'` can help read files
that contain a UTF-8 byte-order mark (BOM), which is sometimes added by
spreadsheet applications.

## 3. Reading CSV files with `csv.reader()`

`csv.reader()` reads each row as a list.

``` python
import csv

with open("employees.csv", "r", newline="", encoding="utf-8-sig") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)
```

A row such as `101,Arsalan,IT,46000` is returned as:

``` python
['101', 'Arsalan', 'IT', '46000']
```

**Important:** Values read from a CSV file are strings by default.
Convert them when numeric operations are needed:

``` python
employee_id = int(row[0])
salary = int(row[3])
```

## 4. Reading CSV files with `csv.DictReader()`

`csv.DictReader()` uses the header row as dictionary keys. Each record
becomes a dictionary.

``` python
with open("employees.csv", "r", newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)

    for employee in reader:
        print(employee["Name"])
        print(employee["Salary"])
```

This is convenient when columns have meaningful names because you can
access values by key instead of numeric index.

## 5. Writing CSV files with `csv.writer()`

Use `csv.writer()` to write rows.

``` python
with open("new_employees.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow(["Employee_ID", "Name", "Department", "Salary"])
    writer.writerow([101, "Arsalan", "IT", 46000])
    writer.writerow([102, "Rahul", "HR", 38000])
```

-   `writerow()` writes one row.
-   `writerows()` writes multiple rows.

``` python
rows = [
    [103, "Sameer", "Finance", 40000],
    [104, "Aditya", "Marketing", 50000]
]

writer.writerows(rows)
```

## 6. Writing dictionaries with `csv.DictWriter()`

`DictWriter` writes dictionary records using named columns.

``` python
fieldnames = ["Employee_ID", "Name", "Department", "Salary"]

with open("employees.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerow({
        "Employee_ID": 101,
        "Name": "Arsalan",
        "Department": "IT",
        "Salary": 46000
    })
```

-   `fieldnames` defines the column names and their order.
-   `writeheader()` writes the header row.
-   `writerow()` writes one dictionary.
-   `writerows()` writes multiple dictionaries.

## 7. File modes used with CSV

  Mode   Meaning
  ------ -----------------------------------------------
  `r`    Read an existing file
  `w`    Write a file; replaces existing content
  `a`    Append new content to the end
  `x`    Create a new file; fails if it already exists

Be careful with `w`: opening a file in this mode removes its previous
contents.

## 8. Searching for an employee

A common approach is to read records and compare the entered ID.

``` python
employee_found = False

with open("employees.csv", "r", newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)

    for employee in reader:
        if int(employee["Employee_ID"]) == search_id:
            print(employee)
            employee_found = True
            break

if not employee_found:
    print("Employee not found")
```

A Boolean flag such as `employee_found` records whether a matching
record was located.

## 9. Adding an employee

Typical steps:

1.  Read the existing records.
2.  Validate the new Employee ID.
3.  Check that the ID is not already present.
4.  Validate the name and department.
5.  Validate that salary is a positive integer.
6.  Append the new record using append mode (`a`).

When appending with `DictWriter`, use `writeheader()` only when creating
a new or empty file. Otherwise, another header row may be added in the
middle of the data.

## 10. Updating a record

A safe beginner-friendly pattern is:

1.  Read all records into a list.
2.  Find the matching employee.
3.  Change the required value in memory.
4.  Open the file in `w` mode.
5.  Write the header and all updated records again.

When rewriting with `DictWriter`, write the header first, then use
`writerows(employees)`.

## 11. Deleting a record

Do not remove elements from a list while iterating over that same list.
Instead, build a new list containing only the records that should
remain.

``` python
updated_employees = []

for employee in employees:
    if int(employee["Employee_ID"]) != emp_id:
        updated_employees.append(employee)
```

Then rewrite the CSV file with the remaining records.

## 12. Employee Management System -- mini-project

The Day 22 mini-project is a menu-driven Employee Management System
using a CSV file.

Suggested menu:

1.  Display All Employees
2.  Search Employee
3.  Add Employee
4.  Update Salary
5.  Delete Employee
6.  Department-wise Summary
7.  Exit

Useful functions/methods include:

-   `All_emp_disp()` -- display employee records.
-   `search_emp()` -- find a record by Employee ID.
-   `add_emp()` -- validate and add a new employee.
-   `upd_salary()` -- update an employee's salary.
-   `delete_emp()` -- remove an employee.
-   `dep_wis_summery()` -- calculate department statistics.

### Department-wise summary calculations

For the selected department, calculate:

-   Employee count: number of matching records.
-   Total salary: sum of all matching salaries.
-   Average salary: `total_salary / employee_count`.
-   Highest salary: largest salary in the department.
-   Lowest salary: smallest salary in the department.

Check that the department has at least one employee before dividing,
otherwise division by zero can occur.

## 13. Refactoring the EMS into a class

A class groups related data and functions.

``` python
class EmployeeManagementSystem:

    def __init__(self, file_path):
        self.file_path = file_path
```

-   `__init__()` runs when an object is created.
-   `self.file_path` stores the file path on the object.
-   Other methods can use `self.file_path`, so the path does not need to
    be passed to every method.

Example:

``` python
ems = EmployeeManagementSystem("employees.csv")
```

A method can then open the file using:

``` python
with open(self.file_path, "r", newline="", encoding="utf-8-sig") as file:
    ...
```

### A shared data-reading method

A method such as `get_emp_data()` can read the employee list and ask for
an Employee ID. It can return both values:

``` python
return employees, emp_id
```

If the file cannot be read or the ID is invalid/not found, it can
return:

``` python
return None, None
```

The calling method checks the result:

``` python
employees, emp_id = self.get_emp_data()

if employees is None:
    return
```

This avoids repeating the same file-reading and ID-searching code in
several methods.

## 14. Exception handling

Common errors to handle:

``` python
try:
    emp_id = int(input("Enter Employee ID: "))
except ValueError:
    print("Enter a valid integer")
```

-   `ValueError`: input cannot be converted to an integer.
-   `FileNotFoundError`: the file does not exist.
-   `PermissionError`: the program does not have permission to access or
    write the file.

Handle errors close to the operation that can cause them, and give the
user a clear message.

## 15. Important reminders

-   CSV data is read as strings; convert numeric values before
    calculations.
-   Use `newline=''` with the `csv` module.
-   Use `DictReader` and `DictWriter` when named columns make code
    easier to understand.
-   Avoid duplicate Employee IDs.
-   Validate empty names/departments and non-positive salaries.
-   Do not modify a list while iterating over it; create a new list for
    deletion.
-   When rewriting a CSV file, write the header once and then all
    records.
-   Test empty files, missing IDs, duplicate IDs, and invalid input.
