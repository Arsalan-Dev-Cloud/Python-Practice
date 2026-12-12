import json

laptop = {
    "Brand": "Asus",
    "Model": "ROG Strix G16",
    "RAM": "16 GB",
    "Storage": "1TB SSD",
    "GPU": "RTX 5050",
    "Price" : 191000
}

print(laptop)
print("Data Type:", type(laptop))
print("Laptop Brand:", laptop["Brand"])
print("Laptop Price:", laptop["Price"])