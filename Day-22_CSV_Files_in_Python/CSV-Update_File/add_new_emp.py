import csv

file_path = "E:/Python-Practice/Day-22_CSV_Files_in_Python/CSV-Files/test_emp.csv"

try:
    fieldnames = ["Employee_ID", "Name", "Department", "Salary"]

    employee_found = False    
    salary_valid = False

    New_Employee = {}

    with open(file_path, "r", newline="", encoding="utf-8-sig") as file:
        data= csv.DictReader(file)

        Employee_ID = input("Enter Employee ID: ")
        
        for row in data:
            if row['Employee_ID'] == Employee_ID:
                employee_found = True
                break               
        
        if employee_found:
            
            print("Employee Already Exists!!!")
        
        else:

            New_Employee["Employee_ID"] = Employee_ID
            
            Name = input("Enter Employee Name: ")
            New_Employee["Name"] = Name
            
            Department = input("Enter Department: ")
            New_Employee["Department"] = Department            
            
            try:
                Salary = int(input("Enter Salary: "))
                if Salary > 0:
                    New_Employee["Salary"] = Salary
                    salary_valid = True
                else:
                    print("Salary must be greater than zero!")
            except ValueError:
                print("Please enter a valid integer salary!")

            if salary_valid:            
                with open(file_path, "a", newline="", encoding="utf-8-sig") as file: 

                    writer = csv.DictWriter(file, fieldnames=fieldnames)

                    if file.tell() == 0:
                        writer.writeheader()

                    writer.writerow(New_Employee)

                print("New Employee Added Successfully")

except FileNotFoundError:
    print("File Not Found!!!")