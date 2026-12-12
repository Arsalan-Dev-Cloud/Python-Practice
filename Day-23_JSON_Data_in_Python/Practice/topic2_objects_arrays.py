import json

employees = [
    
    {
        "Employee_ID" : 101,
        "Name" : "Arsalan",
        "Department" : "IT",
        "Salary" : 46000
    },

    {
        "Employee_ID" : 102,
        "Name" : "Rahul",
        "Department" : "HR",
        "Salary" : 35000
    },

    {
        "Employee_ID" : 103,
        "Name" : "Sameer",
        "Department" : "Finance",
        "Salary" : 40000
    }
]

print("All Employees Record: ")
print(employees)
print()
i = 0

for employee in employees:
    i += 1
    print(f"\n{i}. Employee Information: ")
    print(f"\n{'Employee_ID':<20}: {employee['Employee_ID']}")
    print(f"{'Name':<20}: {employee['Name']}")
    print(f"{'Department':<20}: {employee['Department']}")
    print(f"{'Salary':<20}: {employee['Salary']}")
    print("-" * 40)


print("\nData Type: ", type(employees))
print("Data Type of First Employee: ", type(employees[0]),"\n")
