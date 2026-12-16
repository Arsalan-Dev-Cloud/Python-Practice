import os

path = "E:/Python-Practice/Day-24_OS_and_Pathlib_Modules/Topics/Topic_1_os_intro.py"

result = os.path.splitext(path)

print("Result: ", result)
print("File Name: ", result[0])
print("File Extension: ", result[1])
print("Data Type of Result: ", type(result))