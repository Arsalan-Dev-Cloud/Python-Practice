import os

files_and_folders = os.listdir("E:/Python-Practice")

print(files_and_folders)
print("\nData Type of The Result: ", type(files_and_folders))

for f_f in files_and_folders:
    print("\n",f_f)