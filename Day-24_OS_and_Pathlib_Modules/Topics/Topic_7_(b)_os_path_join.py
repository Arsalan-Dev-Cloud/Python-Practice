import os

main_folder = "E:/Python-Practice"
sub_folder = "Day-24_OS_and_Pathlib_Modules/Topics"
file_name = "Topic_1_os_intro.py"

full_path = os.path.join(main_folder, sub_folder, file_name)

print("Complete Path: ", full_path)
print("Data Type: ", type(full_path))

