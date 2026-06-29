my_tuple = (10, 20, 30, 40, 50)
print("Tuple:", my_tuple)

target = 30
if target in my_tuple:
    index = my_tuple.index(target)
    print(f"Index of {target} is: {index}")
else:
    print(f"{target} is not in the tuple.")
