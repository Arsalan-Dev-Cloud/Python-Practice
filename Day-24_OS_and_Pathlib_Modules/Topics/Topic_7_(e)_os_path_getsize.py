import os

file_path = "E:/Python-Practice/Day-24_OS_and_Pathlib_Modules/Topics/Topic_1_os_intro.py"

file_size = os.path.getsize(file_path)

print("File Size:", file_size, "Bytes")
print("Data Type of file_size:", type(file_size))