import csv

file_path = "E:/Python-Practice/Day-22_CSV_Files_in_Python/CSV-Files/test_emp.csv"

try:
    
    def All_emp_disp():
        with open(file_path, "r", newline="", encoding="utf-8-sig") as file:
            data = csv.DictReader(file)

            print("-" * 65)
            print(
                f"{'Employee ID':<18}"
                f"{'Name':<15}"
                f"{'Department':<20}"
                f"{'Salary':>10}"
            )
            print("-" * 65)

            for row in data:
                print(
                    f"{row['Employee_ID']:<18}"
                    f"{row['Name']:<15}"
                    f"{row['Department']:<20}"
                    f"{row['Salary']:>10}"
                )

            print("-" * 65)


            print("_" * 170)
            print()

    def search_emp():
        with open(file_path, "r", newline="", encoding="utf-8-sig") as file:
            data = csv.DictReader(file)

            emp_found = False
            emp_id = input("Enter Employee ID: ")        
            for row in data:
                if row['Employee_ID'] == emp_id:
                    emp_found = True
                    break

            if emp_found:
                print("\nEmployee Found!!!\n")
                print("-" * 10, "Employee Information", "-" * 10)
                print(f"{'Employee ID':<20}: {row['Employee_ID']}")
                print(f"{'Name':<20}: {row['Name']}")
                print(f"{'Department':<20}: {row['Department']}")
                print(f"{'Salary':<20}: {row['Salary']}")
            else:
                print("Employee Not Found")

            print("_" * 170)
            print()

    def add_emp():
        with open(file_path, "r", newline="", encoding="utf-8-sig") as file:
            data = csv.DictReader(file)

            emp_found = False
            valid_salary = False
            valid_details = True
            new_emp = {}
            fieldnames = ["Employee_ID", "Name", "Department", "Salary"]

            emp_id = input("Enter Employee ID: ").strip()

            if not emp_id:
                print("Employee ID Cannot Be Empty!!!")
                return

            for row in data:
                if row['Employee_ID'] == emp_id:
                    emp_found = True
                    break

            if emp_found:
                
                print("Employee Already Exists")

            else:
                
                new_emp['Employee_ID'] = emp_id
                
                name = input("Enter Employee Name: ").strip()
                if not name:
                    print("Name Cannot be EMPTY!!!")
                    valid_details = False
                else:
                    new_emp['Name'] = name
                
                dep = input("Enter Department: ").strip()
                if not dep:
                    print("Department Cannot be EMPTY!!!")
                    valid_details = False
                else:
                    new_emp['Department'] = dep                

                if valid_details:
                    try:
                        salary = int(input("Enter Salary: "))
                        
                        if salary > 0:
                            new_emp['Salary'] = salary
                            valid_salary = True
                        else:
                            print("Salary must be greater than zero")
                    
                    except ValueError:
                        print("Please Enter a Valid integer salary!")
                else:
                    print("Enter Valid Details...")

                if valid_details and valid_salary:
                    with open(file_path, "a", newline="", encoding="utf-8-sig") as file:
                        writer = csv.DictWriter(file, fieldnames=fieldnames)

                        if file.tell() == 0:
                            writer.writeheader()

                        writer.writerow(new_emp)

                    print("\nNew Employee Added Successfully!!!!!")
                
            print("_" * 170)
            print()

    def upd_salary():
        
        with open(file_path, "r", newline="", encoding="utf-8-sig") as file:
            data = csv.DictReader(file)
            fieldnames = data.fieldnames

            employees = []
            emp_found = False
            valid_salary = False

            emp_id = input("Enter Employee ID: ")

            for row in data:
                if row['Employee_ID'] == emp_id:
                    emp_found = True

                    try:
                        new_salary = int(input("Enter New Salary = "))

                        if new_salary > 0:
                            valid_salary = True
                            row['Salary'] = new_salary
                        else:
                            print("Invalid Salary!")                    
                    except ValueError:
                        print("Please Enter a Valid Integer Number!!")

                employees.append(row)


        if emp_found and valid_salary:
            with open(file_path, "w", newline="", encoding="utf-8-sig") as file:
                writer = csv.DictWriter(file, fieldnames=fieldnames)

                if file.tell() == 0:
                    writer.writeheader()                        
                        
                writer.writerows(employees)

            print("Employee Salary Updated Successfully!")

        elif emp_found and not valid_salary:
            print("Salary was not Updated!!!")
        else:
            print("Employee Not Found!!!")

    def delete_emp():
        with open(file_path, "r", newline="", encoding="utf-8-sig") as file:
            data = csv.DictReader(file)
            fieldnames = data.fieldnames

            employees = []
            emp_found = False

            emp_id = input("Enter Employee ID: ")
            for row in data:
                if row['Employee_ID'] == emp_id:
                    emp_found = True
                else:
                    employees.append(row)

        if emp_found:
            with open(file_path, "w", newline="", encoding="utf-8-sig") as file:
                writer = csv.DictWriter(file, fieldnames=fieldnames)

                if file.tell() == 0:
                    writer.writeheader()

                writer.writerows(employees)

            print("Employee Deleted Successfully!!")
        else:
            print("Employee Not Found")

        print("_" * 170)
        print()


    def dep_wis_summery():

        dep = []

        with open(file_path, "r", newline="", encoding="utf-8-sig") as file:
            data = csv.DictReader(file)

            for row in data:
                if row['Department'] not in dep:
                    dep.append(row['Department'])

            for i in range(len(dep)):
                print(" " * 5, i + 1, ".", dep[i])

            print()
            dep_name = input("Enter Department: ")

            if dep_name.lower() not in [d.lower() for d in dep]:
                print("Department Not Found!!!")
            else:
                file.seek(0)
                data = csv.DictReader(file)

                salary_x = []
                total_salary = 0
                highest_salary = 0
                lowest_salary = 0
                total_emp = 0
                
                for row in data:
                    if row['Department'].lower() == dep_name.lower():                                            
                        salary_x.append(int(row['Salary']))
                        total_emp += 1

                for i in range(len(salary_x)):
                    hig_count = 0
                    low_count = 0
                    for j in range(len(salary_x)):
                        if salary_x[i] >= salary_x[j] and i != j:
                            hig_count += 1

                        if salary_x[i] <= salary_x[j] and i != j:
                            low_count += 1   

                    if hig_count == len(salary_x) - 1:
                        highest_salary = salary_x[i]

                    if low_count == len(salary_x) - 1:
                        lowest_salary = salary_x[i]

                for salary in salary_x:
                    total_salary += salary

                avg_salary = total_salary / total_emp

                print(f"\n{'Total Employees':<20}: {total_emp}")
                print(f"{'Total Salary':<20}: {total_salary}")
                print(f"{'Average Salary':<20}: {avg_salary:.2f}")
                print(f"{'Highest Salary':<20}: {highest_salary}")
                print(f"{'Lowest Salary':<20}: {lowest_salary}")    

            print("_" * 170)
            print()            
            

    while True:
        print("\n======Employee Management System========")
        print("1. Display All Employees")
        print("2. Search Employee")
        print("3. Add Employee")
        print("4. Update Salary")
        print("5. Delete Employee")
        print("6. Department Wise Summery")
        print("7. Exit\n")

        try:
            choice = int(input("Enter Your Choice: "))

            if choice == 1:
                print()
                print("=" * 30, "Display All Employees", "=" * 30)
                print()
                All_emp_disp()
            elif choice == 2:
                print()
                print("=" * 20, "Search Employee", "=" * 20)
                print()
                search_emp()
            elif choice == 3:
                print()
                print("=" * 20, "Add Employee", "=" * 20)
                print()
                add_emp()
            elif choice == 4:
                print()
                print("=" * 20, "Update Salary", "=" * 20)
                print()
                upd_salary()
            elif choice == 5:
                print()
                print("=" * 20, "Delete Employee", "=" * 20)
                print()
                delete_emp()
            elif choice == 6:
                print()
                print("=" * 20, "Department Wise Summery", "=" * 20)
                print()
                dep_wis_summery()
            elif choice == 7:
                print("\nThank your for using Employee Management System!!!\n")
                break
            else:
                print("Invalid Choice! Please Try Again.")
        except ValueError:
            print("Enter Valid Number!!!")

except FileNotFoundError:
    print("File Not Found")