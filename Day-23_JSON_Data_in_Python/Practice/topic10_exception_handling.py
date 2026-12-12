import json

file_path = "E:/Python-Practice/Day-23_JSON_Data_in_Python/JSON-Files/employees.json"

try:
    with open(file_path, "r") as file:
        employees = json.load(file)

        print("Employees Data Loaded Successfully!!!\n")
        for employee in employees:
            print(employee)
            
except FileNotFoundError:
    print("File Not Found!!!")

except json.JSONDecodeError:
    print("Error: Invalid Json Data!")

except PermissionError:
    print("Error: Permission denied!")