my_dict = {'apple': 5, 'banana': 3, 'cherry': 10}
print("Dictionary:", my_dict)

print("\nPrinting keys alone:")
for key in my_dict.keys():
    print(key)

print("\nPrinting values alone:")
for value in my_dict.values():
    print(value)

print("\nPrinting both keys and values:")
for key, value in my_dict.items():
    print(f"Key: {key}, Value: {value}")
