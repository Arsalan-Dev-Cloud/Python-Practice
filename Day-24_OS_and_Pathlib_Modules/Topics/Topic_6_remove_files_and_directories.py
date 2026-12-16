import os

os.remove("E:/Python-Practice/OS_Mkdir_Test/test1.py")
print("Test1.py File Removed Successfully")

os.rmdir("E:/Python-Practice/OS_Mkdir_Test")
print("OS_Mkdir_Test Folder Deleted Successfully")

os.removedirs("E:/Python-Practice/Parent/Child/Grandchild")
print("Parent Folder and Its Sub-Folders Deleted Successfully")