from pathlib import Path

file_path = Path("E:/Python-Practice/Day-24_OS_and_Pathlib_Modules/files/text.txt")

with file_path.open("w") as file:
    file.write("Welcome to Pathlib Module of Python\n")

    
data = file_path.read_text()
print("\nFile Content:" , data)

with file_path.open("a") as file:
    file.write("I am learning file handling using pathlib.")

data = file_path.read_text()
print("Updated Content of File:", data)


# Output:-

"""
File Content: Welcome to Pathlib Module of Python

Updated Content of File: Welcome to Pathlib Module of Python
I am learning file handling using pathlib.
"""