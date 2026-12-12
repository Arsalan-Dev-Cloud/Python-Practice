import json

file_path = "E:/Python-Practice/Day-23_JSON_Data_in_Python/JSON-Files/employees.json"

with open(file_path, "r") as file:
    employees = json.load(file)

total_salary = 0

print()
print("=" * 30, "EMPLOYEE RECORDS", "=" *30)

for employee in employees:
    print(employee)
    total_salary += employee['Salary']

print("\nData Type of Employees: ", type(employees))

print("\nFirst Employee Name: ", employees[0]['Name'])
print("Third Employee Department: ", employees[2]['Department'])

print("\nTotal Salary: ", total_salary, "\n")