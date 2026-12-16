from pathlib import Path

path = Path("E:/Python-Practice/Day-24_OS_and_Pathlib_Modules/Topics/Topic_1_os_intro.py")

print("Full Path:", path)
print("Path Exists:", path.exists())
print("Is File:", path.is_file())
print("Is Directory:", path.is_dir())

print("\nAfter Creating Another Object, and Change Some Components In Path\n")

path = Path("E:/Python-Practice/Day-24_OS_and_Pathlib_Modules")
print("Full Path:", path)
print("Directory Path Exists:", path.exists())
print("Is Directory:", path.is_dir())