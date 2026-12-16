# Day 24 – OS and pathlib Modules in Python

## 1. Introduction to the OS Module

The `os` module in Python helps us interact with the operating system. We can use it to manage files, directories, and paths.

### Importing the OS module

```python
import os
```

Some important uses:
- Get the current working directory.
- Change directories.
- List files and folders.
- Create directories.
- Delete files and directories.
- Work with file paths.

---

## 2. Getting the Current Working Directory

`os.getcwd()` returns the current working directory of the Python program.

### Example

```python
import os

current_dir = os.getcwd()

print("Current Directory:", current_dir)
```

### Output

```text
Current Directory: E:\Python-Practice
```

**Remember:** `getcwd()` means Get Current Working Directory.

---

## 3. Changing the Current Working Directory

`os.chdir()` changes the current working directory.

### Example

```python
import os

os.chdir("E:/Python-Practice")

print(os.getcwd())
```

### Output

```text
E:\Python-Practice
```

**Remember:** `chdir()` means Change Directory.

---

## 4. Listing Files and Folders

`os.listdir()` returns the names of all files and directories inside a given location.

### Example

```python
import os

items = os.listdir("E:/Python-Practice")

for item in items:
    print(item)
```

### Output

```text
Day-21_Advanced_File_Handling_in_Python
Day-22_CSV_Files_in_Python
Day-23_JSON_Data_in_Python
Day-24_OS_and_Pathlib_Modules
```

---

## 5. Creating Directories

We can create directories using `os.mkdir()` and `os.makedirs()`.

### A. os.mkdir()

Creates a single directory.

```python
import os

os.mkdir("E:/Python-Practice/Test")
print("Directory Created Successfully!")
```

### B. os.makedirs()

Creates multiple nested directories.

```python
import os

os.makedirs("E:/Python-Practice/Parent/Child/Grandchild")

print("Directories Created Successfully!")
```

### Difference

| Method | Purpose |
|---|---|
| `os.mkdir()` | Creates one directory |
| `os.makedirs()` | Creates nested directories |

To avoid an error if directories already exist:

```python
os.makedirs("E:/Python-Practice/Parent/Child", exist_ok=True)
```

---

## 6. Removing Files and Directories

Python provides three important methods for deleting files and directories.

### A. os.remove()

Deletes a file.

```python
import os

os.remove("E:/Python-Practice/test.txt")

print("File Removed Successfully!")
```

### B. os.rmdir()

Deletes an empty directory.

```python
import os

os.rmdir("E:/Python-Practice/Test")

print("Directory Removed Successfully!")
```

### C. os.removedirs()

Deletes empty nested directories, starting from the deepest directory.

```python
import os

os.removedirs("E:/Python-Practice/Parent/Child/Grandchild")

print("Directories Removed Successfully!")
```

### Difference

| Method | Purpose |
|---|---|
| `os.remove()` | Deletes a file |
| `os.rmdir()` | Deletes an empty directory |
| `os.removedirs()` | Deletes empty nested directories |

**Important:** These directory-removal methods cannot delete non-empty directories.

---

## 7. Working with Paths Using os.path

The `os.path` module provides useful functions for checking and manipulating file paths.

### A. exists()

Checks whether a path exists.

```python
import os

path = "E:/Python-Practice"

print(os.path.exists(path))
```

### Output

```text
True
```

### B. isfile()

Checks whether a path is a file.

```python
print(os.path.isfile("E:/Python-Practice/test.txt"))
```

### C. isdir()

Checks whether a path is a directory.

```python
print(os.path.isdir("E:/Python-Practice"))
```

### D. basename()

Returns the final name of a path.

```python
path = "E:/Python-Practice/test.txt"

print(os.path.basename(path))
```

Output:

```text
test.txt
```

### E. dirname()

Returns the directory part of a path.

```python
path = "E:/Python-Practice/test.txt"

print(os.path.dirname(path))
```

Output:

```text
E:/Python-Practice
```

### F. join()

Joins two or more path components.

```python
import os

path = os.path.join("E:/Python-Practice", "test.txt")

print(path)
```

### G. split()

Splits a path into directory and filename.

```python
path = "E:/Python-Practice/test.txt"

print(os.path.split(path))
```

Output:

```text
('E:/Python-Practice', 'test.txt')
```

### H. splitext()

Separates a filename from its extension.

```python
path = "employee.csv"

print(os.path.splitext(path))
```

Output:

```text
('employee', '.csv')
```

### I. getsize()

Returns the size of a file in bytes.

```python
import os

size = os.path.getsize("E:/Python-Practice/test.txt")

print("File Size:", size, "Bytes")
```

---

# Part 2 – pathlib Module

## 8. Introduction to pathlib

The `pathlib` module provides an object-oriented way to work with file and directory paths.

It is generally easier to read and use than manually handling paths with strings.

### Importing pathlib

```python
from pathlib import Path
```

### Creating a Path object

```python
from pathlib import Path

file_path = Path("E:/Python-Practice/test.txt")

print(file_path)
print(type(file_path))
```

Output:

```text
E:\Python-Practice\test.txt
<class 'pathlib.WindowsPath'>
```

**Remember:** `Path()` creates a path object.

---

## 9. Creating and Checking Paths Using Path

### A. exists()

Checks whether a path exists.

```python
from pathlib import Path

path = Path("E:/Python-Practice")

print(path.exists())
```

### B. is_file()

Checks whether the path is a file.

```python
path = Path("E:/Python-Practice/test.txt")

print(path.is_file())
```

### C. is_dir()

Checks whether the path is a directory.

```python
path = Path("E:/Python-Practice")

print(path.is_dir())
```

### D. name

Returns the final name of the path.

```python
path = Path("E:/Python-Practice/test.txt")

print(path.name)
```

Output:

```text
test.txt
```

### E. parent

Returns the parent directory.

```python
path = Path("E:/Python-Practice/test.txt")

print(path.parent)
```

Output:

```text
E:\Python-Practice
```

---

## 10. Creating Directories Using pathlib

`Path.mkdir()` creates a directory.

### Example

```python
from pathlib import Path

folder = Path("E:/Python-Practice/Test")

folder.mkdir()

print("Directory Created Successfully!")
```

### Creating nested directories

Use `parents=True`.

```python
folder = Path("E:/Python-Practice/Parent/Child/Grandchild")

folder.mkdir(parents=True)
```

### Avoiding an error if a directory already exists

Use `exist_ok=True`.

```python
folder.mkdir(parents=True, exist_ok=True)
```

| Parameter | Purpose |
|---|---|
| `parents=True` | Creates missing parent directories |
| `exist_ok=True` | Does not raise an error if the directory already exists |

**Important:** `exist_ok=True` does not ignore an existing file with the same name.

---

## 11. Reading and Writing Files Using pathlib

### A. write_text()

Writes text into a file. If the file does not exist, it creates it. If it already exists, its previous content is overwritten.

```python
from pathlib import Path

file = Path("E:/Python-Practice/test.txt")

file.write_text("Hello Python!")

print("Data Written Successfully!")
```

### B. read_text()

Reads the complete text content of a file.

```python
data = file.read_text()

print(data)
```

Output:

```text
Hello Python!
```

### C. open()

Opens a file using different modes.

```python
from pathlib import Path

file_path = Path("E:/Python-Practice/test.txt")

with file_path.open("w") as file:
    file.write("Welcome to Python")

with file_path.open("a") as file:
    file.write("\nLearning pathlib")

with file_path.open("r") as file:
    print(file.read())
```

### Important file modes

| Mode | Purpose |
|---|---|
| `"r"` | Read a file |
| `"w"` | Write and overwrite a file |
| `"a"` | Append content to a file |
| `"x"` | Create a new file; raises an error if it already exists |

### Using encoding

```python
with file_path.open("a", encoding="utf-8") as file:
    file.write("\nHello Again")
```

---

## 12. Renaming and Deleting Files

### A. rename()

Renames or moves a file to a new path.

```python
from pathlib import Path

file = Path("E:/Python-Practice/test.txt")

new_file = file.rename("E:/Python-Practice/renamed.txt")

print("New File Path:", new_file)
```

### B. unlink()

Deletes a file.

```python
from pathlib import Path

file = Path("E:/Python-Practice/renamed.txt")

file.unlink()

print("File Deleted Successfully!")
```

### C. rmdir()

Deletes an empty directory.

```python
from pathlib import Path

folder = Path("E:/Python-Practice/Test")

folder.rmdir()

print("Directory Deleted Successfully!")
```

**Important:** `rmdir()` only works when the directory is empty.

---

# Part 3 – Five Additional pathlib Functions

## 13. Path.iterdir()

`iterdir()` returns the contents of a directory, including files and subdirectories.

### Example

```python
from pathlib import Path

folder = Path("E:/Python-Practice")

for item in folder.iterdir():
    print(item)
```

**Remember:** `iterdir()` lists the immediate contents of a directory. It does not recursively list all nested contents.

## 14. Path.glob()

`glob()` searches for files and directories using a pattern.

### Example 1: Find Python files

```python
from pathlib import Path

folder = Path("E:/Python-Practice")

for file in folder.glob("*.py"):
    print(file)
```

### Example 2: Find text files

```python
for file in folder.glob("*.txt"):
    print(file)
```

**Remember:** `*.py` means all files with the `.py` extension in that directory.

## 15. Path.resolve()

`resolve()` returns the absolute, resolved path.

### Example

```python
from pathlib import Path

file = Path("test.txt")

print(file.resolve())
```

Output example:

```text
E:\Python-Practice\test.txt
```

The exact output depends on the current working directory and the file's location.

## 16. Path.suffix and Path.stem

These properties help us get the filename and extension separately.

### Example

```python
from pathlib import Path

file = Path("employee.csv")

print("Name:", file.name)
print("Stem:", file.stem)
print("Suffix:", file.suffix)
```

Output:

```text
Name: employee.csv
Stem: employee
Suffix: .csv
```

| Property | Purpose |
|---|---|
| `name` | Complete filename |
| `stem` | Filename without extension |
| `suffix` | File extension |

## 17. Path.touch()

`touch()` creates an empty file if it does not exist. If the file already exists, it updates its modification time by default.

### Example

```python
from pathlib import Path

file = Path("E:/Python-Practice/new_file.txt")

file.touch()

print("File Created Successfully!")
```

**Remember:** `touch()` creates an empty file. It does not write text content into it.

---

# Part 4 – Important Differences

## 18. os Module vs pathlib Module

| os Module | pathlib Module |
|---|---|
| `os.getcwd()` | No direct equivalent needed for basic Path creation |
| `os.listdir()` | `Path.iterdir()` |
| `os.mkdir()` | `Path.mkdir()` |
| `os.remove()` | `Path.unlink()` |
| `os.rmdir()` | `Path.rmdir()` |
| `os.path.exists()` | `Path.exists()` |
| `os.path.isfile()` | `Path.is_file()` |
| `os.path.isdir()` | `Path.is_dir()` |
| `os.path.basename()` | `Path.name` |
| `os.path.dirname()` | `Path.parent` |
| `os.path.join()` | `/` operator with Path objects |
| `os.path.getsize()` | `Path.stat().st_size` |

## 19. Important File and Directory Methods

| Method | Purpose |
|---|---|
| `mkdir()` | Creates a directory |
| `write_text()` | Writes text into a file |
| `read_text()` | Reads text from a file |
| `open()` | Opens a file |
| `rename()` | Renames or moves a path |
| `unlink()` | Deletes a file |
| `rmdir()` | Deletes an empty directory |
| `iterdir()` | Lists directory contents |
| `glob()` | Searches using patterns |
| `resolve()` | Gets the resolved absolute path |
| `touch()` | Creates an empty file |
| `stat()` | Gets file information |

---

# Part 5 – Mini Project

## 20. File and Directory Management System

**Project name:** File & Directory Management System

**Technologies:** Python, `os`, `pathlib`, OOP, exception handling.

### Project objectives

The purpose of this project is to practise file and directory management using Python.

### Features

1. Display current directory.
2. List files and folders.
3. Create a directory.
4. Create a file.
5. Write into a file.
6. Read a file.
7. Rename a file.
8. Delete a file.
9. Delete an empty directory.
10. Check whether a path exists.
11. Exit the application.

### Important methods used in the project

```python
os.getcwd()
os.listdir()
Path.mkdir()
Path.open()
Path.read_text()
Path.is_file()
Path.is_dir()
Path.exists()
Path.rename()
Path.unlink()
Path.rmdir()
Path.stat()
Path.rglob()
```

### Important concepts practised

- Classes and objects.
- Constructor (`__init__`).
- Instance variables (`self.file_path`).
- Methods.
- `while` loops.
- `if`, `elif`, and `else`.
- Exception handling (`try`, `except`).
- File handling.
- Directory management.
- List comprehensions and generator expressions.
- File size calculation and formatting.

---

# Part 6 – Interview and Revision Questions

### Q1. What is the OS module?

The OS module allows Python programs to interact with the operating system and manage files and directories.

### Q2. What is pathlib?

`pathlib` is a Python module that provides an object-oriented way to work with filesystem paths.

### Q3. Difference between `os.mkdir()` and `os.makedirs()`?

`os.mkdir()` creates one directory, whereas `os.makedirs()` can create nested directories.

### Q4. Difference between `Path.unlink()` and `Path.rmdir()`?

`unlink()` deletes a file, whereas `rmdir()` deletes an empty directory.

### Q5. What is the use of `Path.exists()`?

It checks whether a file or directory exists.

### Q6. What is the use of `Path.glob()`?

It searches for files and directories using patterns.

### Q7. What is the use of `Path.iterdir()`?

It lists the immediate contents of a directory.

### Q8. What is the use of `Path.touch()`?

It creates an empty file if it does not exist.

### Q9. What is the use of `Path.resolve()`?

It returns the resolved absolute path.

### Q10. What is the difference between `"w"` and `"a"` modes?

`"w"` overwrites existing content, whereas `"a"` adds content at the end of the file.

---

# Day 24 – Final Summary

In this day, we learned how to work with the operating system, files, directories, and paths using the `os` and `pathlib` modules.

We also created a practical File & Directory Management System using OOP and exception handling.

**Most important topics to remember:**

1. `os.getcwd()` and `os.chdir()`
2. `os.listdir()`
3. `os.mkdir()` and `os.makedirs()`
4. `os.remove()` and `os.rmdir()`
5. `os.path`
6. `Path()`
7. `exists()`, `is_file()`, and `is_dir()`
8. `mkdir()`, `open()`, `read_text()`, and `write_text()`
9. `rename()`, `unlink()`, and `rmdir()`
10. `iterdir()`, `glob()`, `resolve()`, `stem`, `suffix`, and `touch()`

**Day 24 completed – OS and pathlib Modules in Python.**
