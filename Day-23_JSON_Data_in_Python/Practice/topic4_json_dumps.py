import json

laptop = {
    "Brand" : "ASUS",
    "Model" : "ROG Strix G16",
    "RAM" : "16 GB",
    "Storage" : "1TB SSD",
    "GPU" : "RTX 5050",
    "Price" : 191000
}

json_data = json.dumps(laptop, indent=4)

print("\nOriginal Dictionary: \n")
print(laptop)
print("Data Type: ", type(laptop))

print("\nConverted to Json Format: \n")
print(json_data)
print("Data Type: ", type(json_data), "\n")