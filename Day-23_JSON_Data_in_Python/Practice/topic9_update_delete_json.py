import json

file_path = "E:/Python-Practice/Day-23_JSON_Data_in_Python/JSON-Files/employees.json"

with open(file_path, "r") as file:
    employees = json.load(file)

updated_employees = []
print("\n========================== Origianl Employees ==========================\n")
for employee in employees:
    print(employee)

    if employee['Employee_ID'] == 102:
        employee['Salary'] = 38000

    if employee['Employee_ID'] != 103:
        updated_employees.append(employee)


with open(file_path, "w") as file:
    json.dump(updated_employees, file, indent=4)


with open(file_path, "r") as file:
    employees = json.load(file)

print("\n========================== Updated Employees ==========================\n")

for employee in employees:
    print(employee)