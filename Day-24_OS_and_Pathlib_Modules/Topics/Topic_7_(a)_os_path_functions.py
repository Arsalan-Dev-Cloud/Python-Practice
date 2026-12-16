import os

path = "E:/Python-Practice/Day-24_OS_and_Pathlib_Modules/Topics/Topic_1_os_intro.py"

print("Path Exists or Not: ", os.path.exists(path))
print("Is It is a file: ", os.path.isfile(path))
print("Is It is a Dirctory: ", os.path.isdir(path))
print("It's Base Name: ", os.path.basename(path))
print("Its Directory Name: ", os.path.dirname(path))