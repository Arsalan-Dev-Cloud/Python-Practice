import csv

file_path = "E:/Python-Practice/Day-22_CSV_Files_in_Python/CSV-Files/test_emp.csv"

try:
    employees = []
    employee_found = False

    emp_id = input("Enter Employee ID to Delete: ")

    with open(file_path, "r", newline="", encoding="utf-8-sig") as file:
        data = csv.DictReader(file)

        for row in data:
            if row['Employee_ID'] == emp_id:
                employee_found = True
            else:
                employees.append(row)

    if employee_found:
        with open(file_path, "w", newline="", encoding="utf-8-sig") as file:
            writer = csv.DictWriter(file, fieldnames=employees[0].keys())

            writer.writeheader()
            writer.writerows(employees)

        print("Employee Deleted Successfully!")

    else:
        print("Employee Not Found!")

except FileNotFoundError:
    print("File Not Found!!!")