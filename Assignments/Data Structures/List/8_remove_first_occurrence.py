my_list = [10, 20, 30, 20, 40]
print("Original list:", my_list)

target = 20
if target in my_list:
    my_list.remove(target)
    print(f"Removed first occurrence of {target}")
else:
    print(f"{target} not found in the list")

print("Updated list:", my_list)
