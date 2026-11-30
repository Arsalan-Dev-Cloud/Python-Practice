import csv

file_path = "E:/Python-Practice/Day-22_CSV_Files_in_Python/CSV-Files/test_emp.csv"

try:
    employees = []
    employee_found = False
    salary_valid = False

    with open(file_path, "r", newline="", encoding="utf-8-sig") as file:
        data = csv.DictReader(file)

        emp_id = input("Enter Employee ID: ")

        for row in data:
            if row['Employee_ID'] == emp_id:
                employee_found = True

                try:
                    new_salary = int(input("Enter New Salary: "))
                    
                    if new_salary > 0:
                        salary_valid = True
                        row['Salary'] = str(new_salary)                       
                    else:
                        print("Invalid Salary!")
                except ValueError:
                    print("Please enter a Valid Number!!")

            employees.append(row)  


    if employee_found and salary_valid:
        with open(file_path, "w", newline="", encoding="utf-8-sig") as file:
            writer = csv.DictWriter(file, fieldnames=employees[0].keys())

            writer.writeheader()
            writer.writerows(employees)

        print("Employees Salary Updated Successfully!")
        
    elif employee_found and not salary_valid:
        print("Salary was not updated.")
        
    else:
        print("Employee Not Found")

except FileNotFoundError:
    print("File Not Found!!!")