from pathlib import Path
import os

class FileDirectoryManager:

    
    def __init__(self, file_path):
        self.file_path = file_path

    
    def display_menu(self):
        
        print()
        print("=" * 10, "File & Directory Management System", "=" * 10, "\n")
        print("1. Display current directory")
        print("2. List files and folders")
        print("3. Create a directory")
        print("4. Create a file")
        print("5. Write Into file")
        print("6. Read a file")
        print("7. Rename a file")
        print("8. Delete a file")
        print("9. Delete an empty directory")
        print("10. Check whether a path exists")
        print("11. Exit")

    
    def get_file_data(self):

        file_name = input("Enter Directory & File Path With Name: ")
        file_loc = self.file_path / file_name

        return file_loc


    def disp_current_dict(self):
        
        current_directory = os.getcwd()
        print("Current Directory: ", current_directory)
        print()
        print("-" * 180)

    
    def format_size(self, size):

        if size >= 1024 * 1024 * 1024:
            return f"{size / (1024 * 1024 * 1024):.2f} GB"

        elif size >= 1024 * 1024:
            return f"{size / (1024 * 1024):.2f} MB"

        elif size >= 1024:
            return f"{size / 1024:.2f} KB"

        else:
            return f"{size} Bytes"

    
    def list_files_folders(self):
        
        items = os.listdir(self.file_path)
        
        for item in items:
            
            item_path = self.file_path / item
            
            if item_path.is_file():
                
                size = item_path.stat().st_size
                formatted_size = self.format_size(size)
                print(f"{item:<50}{'FILE':<15}{formatted_size:<15}")
            
            elif item_path.is_dir():

                total_size = sum(
                    file.stat().st_size
                    for file in item_path.rglob("*")
                    if file.is_file()
                )

                formatted_size = self.format_size(total_size)
                print(f"{item:<50}{'FOLDER':<15}{formatted_size:<15}")

        print()
        print("-" * 180)

    
    def create_dict(self):

        dir_name = input("Enter Name Of Directory: ")
        folder_name = self.file_path / dir_name

        try:

            if folder_name.is_dir():
                print("\nDirectory Already Exists!!!")

            elif folder_name.is_file():
                print("\nA File With This Name Already Exists!!!")

            else:
                folder_name.mkdir()
                print("\nDirectory Created Successfully!!!")

        except PermissionError:
            print("\nPermission Denied!!")

        except OSError as error:
            print("\nDirectory Creation Failed:", error)

        print()
        print("-" * 180)

    
    def create_file(self):

        file_loc = self.get_file_data()

        try:

            content = input("\nEnter Content: \n\n")
            with file_loc.open("x") as file:
                file.write(content)
            
            print("\nFile Created Successfully!!!")

        except FileExistsError:
            print("\nFile Already Exists!!!")

        print()
        print("-" * 180)

    
    def write_into_file(self):

        file_loc = self.get_file_data()

        if not file_loc.is_file():
            print("File Not Exists!! Please Create a File First!!!")
            return

        try:

            print("\nEnter Content (Type END to finish):\n")

            with file_loc.open("a", encoding = "utf-8") as file:

                while True:

                    content = input()

                    if content.upper() == "END":
                        break

                    file.write(content + "\n")

            print("\nContent Appended Successfully!!!")

        except PermissionError:
            print("Permission Denied!! Cannot Access This File")

        print()
        print("-" * 180)

    
    def read_file(self):

        file_loc = self.get_file_data()

        if not file_loc.is_file():
            print("File Not Found!!!")
            return

        try:
            data = file_loc.read_text(encoding="utf-8")
            print("\nFile Content:\n")
            print(data)

        except PermissionError:
            print("Permission Denied!!")

        except UnicodeDecodeError:
            print("Cannot Read File: Unsupported Text Encoding")

        print()
        print("-" * 180)

    
    def rename_file(self):

        file_loc = self.get_file_data()

        if not file_loc.is_file():
            print("\nFile Not Found!!!")
            return

        try:
            
            new_file_name = input("\nEnter New File Name: ")
            new_file_path = file_loc.parent / new_file_name

            if new_file_path.exists():
                
                print("A File or Folder With this name already exists!")
                return
            
            rnmd = file_loc.rename(new_file_path)

            print("\nFile Rename Successfull")
            print("\nNew File Path:", rnmd)

        except PermissionError:
            print("\nPermission Denied!!")

        except OSError as error:
            print("\nRename Failed:", error)

        print()
        print("-" * 180)

    
    def delete_file(self):

        file_loc = self.get_file_data()

        if not file_loc.is_file():
            print("\nFile Not Found!!!")
            return

        try:
            file_loc.unlink()
            print("\nFile Deleted Successfully!!")

        except PermissionError:
            print("Permission Denied!!")

        except OSError as error:
            print("Deletion Failed:", error)

        print()
        print("-" * 180)


    def delete_empty_dict(self):

        file_loc = self.get_file_data()

        if not file_loc.is_dir():
            print("\nDirectory Not Found!!!")
            return

        try:
            file_loc.rmdir()
            print("\nDirectory Deleted Successfully!!")

        except PermissionError:
            print("\nPermission Denied!!")

        except OSError as error:
            print("\nDeletion Failed:", error) 

        print()
        print("-" * 180) 

    
    def chk_path_exist(self):

        file_loc = self.get_file_data()

        if file_loc.is_file():

            print("\nPath Found!!!")
            print("\nIt is a File")

        elif file_loc.is_dir():

            print("\nPath Found!!!")
            print("\nIt is a Directory")

        else:

            print("\nPath Not Found!!!")

        print()
        print("-" * 180)

    
    def run(self):

        while True:     

            self.display_menu()
            
            try:
                choice = int(input("\nEnter Choice: "))
            except ValueError:
                print("\nPlease Enter Valid Integer Value!!!")
                print()
                print("-" * 180)
                continue

            if choice == 1:
                
                print()
                print("=" * 25, "Display current directory", "=" * 25, "\n")
                self.disp_current_dict()

            elif choice == 2:
                
                print()
                print("=" * 25, "List files and folders",  "=" * 25, "\n")
                self.list_files_folders()

            elif choice == 3:

                print()
                print("=" * 25, "Create a directory", "=" * 25, "\n")
                self.create_dict()

            elif choice == 4:

                print()
                print("=" * 25, "Create a file", "=" * 25, "\n")
                self.create_file()

            elif choice == 5:

                print()
                print("=" * 25, "Write Into File", "=" * 25, "\n")
                self.write_into_file()

            elif choice == 6:

                print()
                print("=" * 25, "Read a file", "=" * 25, "\n")
                self.read_file()

            elif choice == 7:

                print()
                print("=" * 25, "Rename a file", "=" * 25, "\n")
                self.rename_file()

            elif choice == 8:

                print()
                print("=" * 25, "Delete a file", "=" * 25, "\n")
                self.delete_file()

            elif choice == 9:

                print()
                print("=" * 25, "Delete an empty directory", "=" * 25, "\n")
                self.delete_empty_dict()

            elif choice == 10:

                print()
                print("=" * 25, "Check whether a path exists", "=" * 25, "\n")
                self.chk_path_exist()

            elif choice == 11:
                
                print("\nThanks For Using File & Folder Management System\n")
                print()
                print("-" * 180)
                break

            else:
                
                print("\nInvalid Choice! Please Try Again.")
                print()
                print("-" * 180)
         




#------------- Main Program ---------------

file_path = Path("E:/Python-Practice")

try:

    fdm = FileDirectoryManager(file_path)

    fdm.run()

except FileNotFoundError:
    print("File Not Found!!!")

except PermissionError:
    print("Permission Denied!! Cannot Access This File")