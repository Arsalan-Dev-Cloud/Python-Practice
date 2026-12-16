from pathlib import Path

file_path = Path("E:/Python-Practice/Day-24_OS_and_Pathlib_Modules/Topics/Topic_1_os_intro.py")

print("Full Path:", file_path)
print("Data Type of file_path", type(file_path))
print("File Name:", file_path.name)
print("Parent Directory:", file_path.parent)