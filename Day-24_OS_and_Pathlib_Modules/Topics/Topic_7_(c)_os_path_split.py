import os

path = "E:/Python-Practice/Day-24_OS_and_Pathlib_Modules/Topics/Topic_1_os_intro.py"

result = os.path.split(path)

print("Result: ", result)
print("Directory Name: ", result[0])
print("File Name: ", result[1])
print("Data Type of Result: ", type(result))