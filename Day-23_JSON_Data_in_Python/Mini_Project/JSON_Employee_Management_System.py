import json

class EmployeeManagementSystem:

    def __init__(self, file_path):
        self.file_path = file_path

    def read_emp_data(self):

        try:
            
            with open(self.file_path, "r") as file:
                employees = json.load(file)

                return employees
        
        except FileNotFoundError:
            print("File Not Found!!!")
        
        except json.JSONDecodeError:
            print("Error: Invalid Json Data!")
        
        return None

    def get_emp_data(self):

        try:
            employees = self.read_emp_data()
    
            if employees is None:
                return None, None        
    
            emp_id = int(input("Enter Employee ID: "))
    
            for employee in employees:
                if employee['Employee_ID'] == emp_id:
                    return employees, emp_id

            print("\nEmploye Not Found!!!")
            print()
            print("-" * 180)
            return None, None

        except ValueError:
            print("Enter Valid Integer")
            return None, None

    def save_emp_data(self, employees):

        try:
            
            with open(self.file_path, "w") as file:
                json.dump(employees, file, indent = 4)

                print("\nEmployees Data Saved Successfully!!!")
        
        except PermissionError:
            print("Error : Permission Denied!")

    def display_all_emp(self):

        employees = self.read_emp_data()

        if employees is None:
            return

        if not employees:
            print("No Employee Record Found!!!")
            return

        print("-" * 70)
        print(f"{'Employee_ID':<15}{'Name':<20}{'Department':<20}{'Salary':<15}")
        print("-" * 70)

        for employee in employees:
            print(
            f"{employee['Employee_ID']:<15}"
            f"{employee['Name']:<20}"
            f"{employee['Department']:<20}"
            f"{employee['Salary']:<15}"
        )

        print("-" * 70)

        print()
        print("-" * 180)

    def search_emp(self):

        employees, emp_id = self.get_emp_data()

        if employees is None:
            return

        for employee in employees:

            if employee['Employee_ID'] == emp_id:

                print(f"{'Employee ID':<15}: {employee['Employee_ID']}")
                print(f"{'Name':<15}: {employee['Name']}")
                print(f"{'Department':<15}: {employee['Department']}")
                print(f"{'Salary':<15}: {employee['Salary']}")
                break

        print()
        print("-" * 180)

    def add_emp(self):

        employees = self.read_emp_data()

        if employees is None:
            return

        try:
            
            emp_id = int(input("Enter Employee ID: "))
        
        except ValueError:
            print("Enter Valid Employee ID!!!")
            return

        for employee in employees:
            
            if employee['Employee_ID'] == emp_id:
                print("\nEmployee Already Exists!!!")
                print()
                print("-" * 180)
                return

        name = input("Enter Employee Name: ").strip()

        if not name:
            print("Name Cannot Be Empty!!!")
            return

        department = input("Enter Department: ").strip()

        if not department:
            print("Department Cannot Be Empty!!!")
            return
        
        try:
            salary = int(input("Enter Salary: "))

            if salary <= 0:
                print("Salary Must Be Greater Than Zero!!!")
                return
        
        except ValueError:
            print("Please Enter a Valid Integer Salary!!!")
            return

        # Save New Employee
            
        new_employees = {
            "Employee_ID": emp_id,
            "Name": name,
            "Department": department,
            "Salary": salary
        }

        employees.append(new_employees)
        print("\nNew Employee Added Successfully!!!")
        self.save_emp_data(employees)

        print()
        print("-" * 180)       

    def update_emp_data(self):

        employees, emp_id = self.get_emp_data()

        if employees is None:
            return None

        def update_name():

            for employee in employees:
                
                if employee['Employee_ID'] == emp_id:
                        
                    name = input("Enter New Name: ").strip()

                    if not name:
                        
                        print("Name Cannot Be Empty!!!")
                        return
                    
                    else:
                        
                        employee['Name'] = name
                        print("\nEmployee Name Updated Successfully!!!")
                        self.save_emp_data(employees) 
                        break

            print()
            print("-" * 100)

        def update_department():

            for employee in employees:
                
                if employee['Employee_ID'] == emp_id:

                    department = input("Enter New Department: ").strip()

                    if not department:
                        
                        print("Department Cannot Be Empty!!!")
                        return
                    
                    else:
                        
                        employee['Department'] = department
                        print("\nEmployee Department Updated Successfully!!!")
                        self.save_emp_data(employees)
                        break

            print()
            print("-" * 100)

        def update_salary():

            for employee in employees:
                
                if employee['Employee_ID'] == emp_id:

                    try:
                        salary = int(input("Enter New Salary: "))

                        if salary <= 0:
                            
                            print("Salary Must Be Greater Than Zero!!!")
                            return                            
                        
                        else:
                            
                            employee['Salary'] = salary
                            print("\nEmployee Salary Updated Successfully!!!")
                            self.save_emp_data(employees)
                            break
                    
                    except ValueError:
                        print("Please Enter Valid Salary Integer!!!")
            print()
            print("-" * 100)

        return  update_name, update_department, update_salary

    def delete_emp(self):

        employees, emp_id = self.get_emp_data()

        if employees is None:
            return

        update_emp = []

        for employee in employees:

            if employee['Employee_ID'] != emp_id:
                update_emp.append(employee)

        self.save_emp_data(update_emp)

        print("\nEmployee Deleted Successfully!!!!!")

        print()
        print("-" * 180)
        
    
    def dep_wise_summery(self):

        employees = self.read_emp_data()

        if employees is None:
            return

        if not employees:
            print("No Employee Record Found!!!")
            return

        dep_list = []
        salary_x = []
        dep_name = []

        total_salary = 0
        highest_salary = 0
        lowest_salary = 0
        emp_count = 0

        # Display available departments
        for employee in employees:
            if employee['Department'] not in dep_name:
                dep_name.append(employee['Department'])

        for i in range(len(dep_name)):
            print(" " * 5, i + 1, ".", dep_name[i])

        dep = input("\nEnter Department To Display Its Summary: ").strip()

        # Find employees belonging to the selected department
        for employee in employees:
            if employee['Department'].lower() == dep.lower():
                emp_count += 1
                dep_list.append(employee)

        # Check whether department exists
        if not dep_list:
            print("\nDepartment Not Found!!!")
            print("-" * 180)
            return

        # Calculate total salary
        for emp in dep_list:
            total_salary += emp['Salary']

        # Store salaries
        for emp in dep_list:
            salary_x.append(emp['Salary'])

        # Calculate average salary
        avg_salary = total_salary / emp_count

        # Calculate highest and lowest salary using nested loops
        for i in range(len(salary_x)):

            high_count = 0
            lowe_count = 0

            for j in range(len(salary_x)):

                if salary_x[i] >= salary_x[j] and i != j:
                    high_count += 1

                if salary_x[i] <= salary_x[j] and i != j:
                    lowe_count += 1

            if high_count == len(salary_x) - 1:
                highest_salary = salary_x[i]

            if lowe_count == len(salary_x) - 1:
                lowest_salary = salary_x[i]

        # Display summary
        print(f"\n{'Department':<20}: {dep.upper()}")
        print(f"{'Total Employees':<20}: {emp_count}")
        print(f"{'Total Salary':<20}: {total_salary}")
        print(f"{'Average Salary':<20}: {avg_salary:.2f}")
        print(f"{'Highest Salary':<20}: {highest_salary}")
        print(f"{'Lowest Salary':<20}: {lowest_salary}")

        print()
        print("-" * 180)

    def run(self):

        while True:

            print("\n====== Employee Management System ======\n")         
            print("1. Display All Employees")
            print("2. Search Employee")
            print("3. Add Employee")
            print("4. Update Employee")
            print("5. Delete Employee")
            print("6. Department Wise Summary")
            print("7. Exit\n")

            try:

                choice = int(input("Enter The Choice: "))

                if choice == 1:
                    print()
                    print("=" * 25, "Display All Employees", "=" * 25, "\n")
                    self.display_all_emp()

                elif choice == 2:
                    print()
                    print("=" * 25, "Search Employee", "=" * 25, "\n")
                    self.search_emp()

                elif choice == 3:
                    print()
                    print( "=" * 25, "Add Employee", "=" * 25, "\n")
                    self.add_emp()

                elif choice == 4:
                    print()
                    print("=" * 25, "Update Employee", "=" * 25, "\n")  

                    update_function = self.update_emp_data()
                                            
                    if update_function is None:
                        continue
                                      
                    update_name, update_department, update_salary = update_function                  

                    while True:

                        print("\n========== Update Fields ========\n")
                        print(f"{"":<5}{'1. Update Name'}")
                        print(f"{"":<5}{'2. Update Department'}")
                        print(f"{"":<5}{'3. Update Salary'}")
                        print(f"{"":<5}{'4. Back To Main Menu'}\n")

                        field = int(input("Choose Field To Update: "))
                        print()

                                                

                        if field == 1:

                            print()
                            print("-" * 15, "Update Name", "-" * 15, "\n")
                            update_name()

                        elif field ==2:

                            print()
                            print("-" * 15, "Update Department", "-" * 15, "\n")
                            update_department()

                        elif field ==3:

                            print()
                            print("-" * 15, "Update Salary", "-" * 15, "\n")
                            update_salary()

                        elif field == 4:
                            
                            print("\nReturning To Main Menu...")
                            break

                        else:
                            print("Invalid Field! Please Try Again.")

                elif choice == 5:

                    print()
                    print("=" * 25, "Delete Employee", "=" * 25, "\n")
                    
                    self.delete_emp()

                elif choice == 6:

                    print()
                    print("=" * 25, "Department Wise Summery", "=" * 25, "\n")
                    self.dep_wise_summery()



                elif choice == 7:

                    print("\nThank You For Using Employee Management System!!!\n")
                    break

                else:
                    print("Invalid Choice! Please Try Again.")
            
            except ValueError:
                print("Enter a Valid Number!!!")


#--------------Main Program--------------

file_path = "E:/Python-Practice/Day-23_JSON_Data_in_Python/JSON-Files/employees.json"

try:
    ems = EmployeeManagementSystem(file_path)

    ems.run()

except FileNotFoundError:
    print("File Not Found!!!")

except PermissionError:
    print("Permission Denied! Cannot Access the Json File")