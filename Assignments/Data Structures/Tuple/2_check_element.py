my_tuple = ('apple', 'banana', 'orange', 'grapes')
print("Tuple:", my_tuple)

target = 'orange'
if target in my_tuple:
    print(f"'{target}' exists in the tuple.")
else:
    print(f"'{target}' does not exist in the tuple.")

target_2 = 'mango'
if target_2 in my_tuple:
    print(f"'{target_2}' exists in the tuple.")
else:
    print(f"'{target_2}' does not exist in the tuple.")
