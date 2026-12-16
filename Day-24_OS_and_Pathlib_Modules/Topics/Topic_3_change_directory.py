import os

print("\nCurrent Working Directory:")
print(os.getcwd())

os.chdir(r"E:\Python-Practice\Day-24_OS_and_Pathlib_Modules")
print("\nNew Working Directory:")
print(os.getcwd())
print("\nType of New Directory: ", type(os.getcwd()))