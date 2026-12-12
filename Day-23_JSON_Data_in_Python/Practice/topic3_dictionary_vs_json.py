import json

laptop = {
    "Brand" : "Asus",
    "Model" : "ROG Strix G16",
    "Price" : 191000,
    "Available" : True,
    "Warranty" : None
}

print("\n========== PYTHON DICTIONARY ==========\n")
print(laptop)
print("Type of Dictionary : ", type(laptop))

json_data = '{"Brand": "ASUS", "Model": "ROG Strix G16", "Price": 191000, "Available": true, "Warrqanty": null}'

print("\n========== JSON DATA ==========\n")
print(json_data)
print("Type of Json : ", type(json_data), "\n")