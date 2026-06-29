test_str = input("Enter a string: ")

reversed_str = test_str[::-1]
if test_str == reversed_str:
    print(f"'{test_str}' is a palindrome.")
else:
    print(f"'{test_str}' is not a palindrome.")
