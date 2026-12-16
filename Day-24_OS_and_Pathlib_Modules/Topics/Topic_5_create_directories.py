import os

os.mkdir("E:/Python-Practice/OS_Mkdir_Test")

print("\nOS_Mkdir_Test Dirctory Created Successfully\n")

os.makedirs("E:/Python-Practice/Parent/Child/Grandchild", exist_ok =True)

print("Directory Creation Using mkdirs() is Successfully Executed")