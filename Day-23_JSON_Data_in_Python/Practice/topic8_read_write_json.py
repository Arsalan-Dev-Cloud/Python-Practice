import json

file_path = "E:/Python-Practice/Day-23_JSON_Data_in_Python/JSON-Files/laptop.json"

laptops = {
    "Brand" : "Asus",
    "Model" : "ROG Strix G16",
    "RAM" : "16 GB DDR5",
    "Storage" : "1TB SSD",
    "GPU" : "RTX 5050",
    "Price" : 191000
}

with open(file_path, "w") as file:
    json.dump(laptops, file, indent=4)

print("\nLaptop Information Saved Successfully!\n")

with open(file_path, "r") as file:
    laptop_data = json.load(file)

print("========== LAPTOP DETAILS ==========")
for key, value in laptop_data.items():
    print(f"{key:<17}: {value}")

print("\nData Type: ", type(laptop_data), "\n")