import json

json_data = '{"Brand": "ASUS", "Model": "ROG Strix G16", "RAM": "16 GB", "GPU": "RTX 5050", "Price": 191000}'

print("\n============ Json Formatted Infomation ============\n")
print(json_data)
print("Data Type:", type(json_data))

laptops = json.loads(json_data)

print("\n============ Dictionary Fromatted Information ============\n")
print(laptops)
print("Data Type:", type(laptops), "\n")

print("Laptop Brand:", laptops["Brand"])
print("Laptop price:", laptops["Price"], "\n")