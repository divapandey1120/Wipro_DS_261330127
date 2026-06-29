my_dict = {'a': 100, 'b': 200, 'c': 300}
print("Dictionary:", my_dict)

key_to_check = 'b'
if key_to_check in my_dict:
    print(f"Key '{key_to_check}' exists in the dictionary with value: {my_dict[key_to_check]}")
else:
    print(f"Key '{key_to_check}' does not exist in the dictionary.")

key_to_check_2 = 'z'
if key_to_check_2 in my_dict:
    print(f"Key '{key_to_check_2}' exists in the dictionary.")
else:
    print(f"Key '{key_to_check_2}' does not exist in the dictionary.")
