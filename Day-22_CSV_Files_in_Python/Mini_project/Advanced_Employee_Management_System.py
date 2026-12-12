
import csv


class EmployeeManagementSystem:

    FIELDNAMES = ["Employee_ID", "Name", "Department", "Salary"]

    def __init__(self, file_path):
        self.file_path = file_path

    # ==========================================
    # 1. READ EMPLOYEE DATA
    # ==========================================

    def read_emp_data(self):

        with open(self.file_path, "r", newline="", encoding="utf-8-sig") as file:
            data = csv.DictReader(file)
            employees = list(data)
            fieldnames = data.fieldnames or self.FIELDNAMES

        return employees, fieldnames

    # ==========================================
    # 2. WRITE EMPLOYEE DATA
    # ==========================================

    def write_emp_data(self, employees, fieldnames=None):

        if fieldnames is None:
            fieldnames = self.FIELDNAMES

        with open(self.file_path, "w", newline="", encoding="utf-8-sig") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)

            writer.writeheader()
            writer.writerows(employees)

    # ==========================================
    # 3. GET EXISTING EMPLOYEE DATA
    # ==========================================

    def get_emp_data(self):

        employees, fieldnames = self.read_emp_data()

        emp_id = input("Enter Employee ID: ").strip()

        for row in employees:
            if row['Employee_ID'] == emp_id:
                return employees, emp_id

        print("Employee Not Found!")
        return None, None

    # ==========================================
    # 4. DISPLAY ALL EMPLOYEES
    # ==========================================

    def All_emp_disp(self):

        employees, fieldnames = self.read_emp_data()

        if not employees:
            print("No Employee Records Found!")
            return

        print("-" * 65)

        print(
            f"{'Employee ID':<18}"
            f"{'Name':<15}"
            f"{'Department':<20}"
            f"{'Salary':>10}"
        )

        print("-" * 65)

        for row in employees:

            print(
                f"{row['Employee_ID']:<18}"
                f"{row['Name']:<15}"
                f"{row['Department']:<20}"
                f"{row['Salary']:>10}"
            )

        print("-" * 65)
        print("_" * 170)
        print()

    # ==========================================
    # 5. SEARCH EMPLOYEE
    # ==========================================

    def search_emp(self, employees, emp_id):

        for row in employees:

            if row['Employee_ID'] == emp_id:

                print("\nEmployee Found!!!\n")

                print("-" * 10, "Employee Information", "-" * 10)

                print(f"{'Employee ID':<20}: {row['Employee_ID']}")
                print(f"{'Name':<20}: {row['Name']}")
                print(f"{'Department':<20}: {row['Department']}")
                print(f"{'Salary':<20}: {row['Salary']}")

                break

        print("_" * 170)
        print()

    # ==========================================
    # 6. ADD EMPLOYEE
    # ==========================================

    def add_emp(self):

        employees, fieldnames = self.read_emp_data()

        emp_found = False
        valid_salary = False
        valid_details = True

        new_emp = {}

        emp_id = input("Enter Employee ID: ").strip()

        if not emp_id:
            print("Employee ID Cannot Be Empty!!!")
            return

        # Check duplicate Employee ID

        for row in employees:

            if row['Employee_ID'] == emp_id:
                emp_found = True
                break

        if emp_found:

            print("Employee Already Exists!")

            return

        new_emp['Employee_ID'] = emp_id

        # Get Employee Name

        name = input("Enter Employee Name: ").strip()

        if not name:

            print("Name Cannot Be Empty!!!")
            valid_details = False

        else:

            new_emp['Name'] = name

        # Get Department

        dep = input("Enter Department: ").strip()

        if not dep:

            print("Department Cannot Be Empty!!!")
            valid_details = False

        else:

            new_emp['Department'] = dep

        # Get Salary

        if valid_details:

            try:

                salary = int(input("Enter Salary: "))

                if salary > 0:

                    new_emp['Salary'] = salary
                    valid_salary = True

                else:

                    print("Salary Must Be Greater Than Zero!")

            except ValueError:

                print("Please Enter a Valid Integer Salary!")

        else:

            print("Enter Valid Details!")

        # Save Employee

        if valid_details and valid_salary:

            employees.append(new_emp)

            self.write_emp_data(employees, fieldnames)

            print("\nNew Employee Added Successfully!!!")

        print("_" * 170)
        print()

    # ==========================================
    # 7. UPDATE EMPLOYEE SALARY
    # ==========================================

    def upd_salary(self):

        employees, emp_id = self.get_emp_data()

        if employees is None:
            return

        valid_salary = False

        for row in employees:

            if row['Employee_ID'] == emp_id:

                try:

                    new_salary = int(input("Enter New Salary: "))

                    if new_salary > 0:

                        row['Salary'] = new_salary
                        valid_salary = True

                    else:

                        print("Salary Must Be Greater Than Zero!")

                except ValueError:

                    print("Please Enter a Valid Integer Salary!")

                break

        if valid_salary:

            self.write_emp_data(employees)

            print("Employee Salary Updated Successfully!")

        else:

            print("Salary Was Not Updated!")

        print("_" * 170)
        print()

    # ==========================================
    # 8. DELETE EMPLOYEE
    # ==========================================

    def delete_emp(self):

        employees, emp_id = self.get_emp_data()

        if employees is None:
            return

        updated_employees = []

        for row in employees:

            if row['Employee_ID'] != emp_id:

                updated_employees.append(row)

        self.write_emp_data(updated_employees)

        print("Employee Deleted Successfully!")

        print("_" * 170)
        print()

    # ==========================================
    # 9. DEPARTMENT-WISE SUMMARY
    # ==========================================

    def dep_wis_summery(self):

        employees, fieldnames = self.read_emp_data()

        if not employees:

            print("No Employee Records Found!")
            return

        departments = []

        # Get unique departments

        for row in employees:

            if row['Department'] not in departments:

                departments.append(row['Department'])

        # Display departments

        print("\nAvailable Departments:\n")

        for i, department in enumerate(departments, start=1):

            print(f"     {i}. {department}")

        print()

        dep_name = input("Enter Department: ").strip()

        # Check department

        if dep_name.lower() not in [d.lower() for d in departments]:

            print("Department Not Found!")

            return

        # Get department employees

        dep_employees = []

        for row in employees:

            if row['Department'].lower() == dep_name.lower():

                dep_employees.append(row)

        # Calculate salary statistics

        salaries = [int(row['Salary']) for row in dep_employees]

        total_emp = len(dep_employees)

        total_salary = sum(salaries)

        avg_salary = total_salary / total_emp

        highest_salary = max(salaries)

        lowest_salary = min(salaries)

        # Display summary

        print("\n", "-" * 15, "Department Summary", "-" * 15)

        print(f"{'Department':<20}: {dep_name}")
        print(f"{'Total Employees':<20}: {total_emp}")
        print(f"{'Total Salary':<20}: {total_salary}")
        print(f"{'Average Salary':<20}: {avg_salary:.2f}")
        print(f"{'Highest Salary':<20}: {highest_salary}")
        print(f"{'Lowest Salary':<20}: {lowest_salary}")

        print("_" * 170)
        print()

    # ==========================================
    # 10. MAIN MENU
    # ==========================================

    def run(self):

        while True:

            print("\n====== Employee Management System ======")

            print("1. Display All Employees")
            print("2. Search Employee")
            print("3. Add Employee")
            print("4. Update Salary")
            print("5. Delete Employee")
            print("6. Department Wise Summary")
            print("7. Exit\n")

            try:

                choice = int(input("Enter Your Choice: "))

                if choice == 1:

                    print("\n", "=" * 25, "Display All Employees", "=" * 25)
                    self.All_emp_disp()

                elif choice == 2:

                    print("\n", "=" * 25, "Search Employee", "=" * 25)

                    employees, emp_id = self.get_emp_data()

                    if employees is not None:

                        self.search_emp(employees, emp_id)

                elif choice == 3:

                    print("\n", "=" * 25, "Add Employee", "=" * 25)
                    self.add_emp()

                elif choice == 4:

                    print("\n", "=" * 25, "Update Salary", "=" * 25)
                    self.upd_salary()

                elif choice == 5:

                    print("\n", "=" * 25, "Delete Employee", "=" * 25)
                    self.delete_emp()

                elif choice == 6:

                    print("\n", "=" * 25, "Department Wise Summary", "=" * 25)
                    self.dep_wis_summery()

                elif choice == 7:

                    print("\nThank You for Using Employee Management System!!!\n")
                    break

                else:

                    print("Invalid Choice! Please Try Again.")

            except ValueError:

                print("Enter a Valid Number!")


# ==========================================
# MAIN PROGRAM
# ==========================================

file_path = "E:/Python-Practice/Day-22_CSV_Files_in_Python/CSV-Files/employees.csv"

try:

    ems = EmployeeManagementSystem(file_path)

    ems.run()

except FileNotFoundError:

    print("File Not Found!")

except PermissionError:

    print("Permission Denied! Cannot Access the CSV File.")

except csv.Error as error:

    print("CSV Error:", error)
