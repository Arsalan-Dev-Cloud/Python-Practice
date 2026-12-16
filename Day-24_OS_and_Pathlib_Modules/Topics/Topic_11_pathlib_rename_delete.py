from pathlib import Path

file_path = Path("E:/Python-Practice/Day-24_OS_and_Pathlib_Modules/files/text1.txt")

new_path = file_path.rename("E:/Python-Practice/Day-24_OS_and_Pathlib_Modules/files/renamed_text1.txt")

print("File Path:", file_path)
print("New File Path:", new_path)

new_path.unlink()
print("File Deleted Successfully")

# Output:-

"""
File Path: E:\Python-Practice\Day-24_OS_and_Pathlib_Modules\files\text1.txt
New File Path: E:\Python-Practice\Day-24_OS_and_Pathlib_Modules\files\renamed_text1.txt
File Deleted Successfully
"""