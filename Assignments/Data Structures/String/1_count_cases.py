test_str = input("Enter a string: ")
upper_count = 0
lower_count = 0

for char in test_str:
    if char.isupper():
        upper_count += 1
    elif char.islower():
        lower_count += 1

print("Uppercase letters:", upper_count)
print("Lowercase letters:", lower_count)
