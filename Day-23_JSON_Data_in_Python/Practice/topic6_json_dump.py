import json

employees = [
    
    {
        "Employee_ID": 101,
        "Name": "Arsalan",
        "Department": "IT",
        "Salary": 46000
    },

    {
        "Employee_ID": 102,
        "Name": "Rahul",
        "Department": "HR",
        "Salary": 35000
    },

    {
        "Employee_ID": 103,
        "Name": "Sameer",
        "Department": "Finance",
        "Salary": 40000
    }
]


file_path = "E:/Python-Practice/Day-23_JSON_Data_in_Python/JSON-Files/employees.json"

with open(file_path, "w") as file:
    json.dump(employees, file, indent=4)

print("Employees Information Saved Successfully")