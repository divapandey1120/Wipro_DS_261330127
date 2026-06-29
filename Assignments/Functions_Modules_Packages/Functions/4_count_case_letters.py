def count_case_letters(s):
    upper_count = 0
    lower_count = 0
    for char in s:
        if char.isupper():
            upper_count += 1
        elif char.islower():
            lower_count += 1
    print("No. of Upper case characters :", upper_count)
    print("No. of Lower case Characters :", lower_count)

if __name__ == "__main__":
    test_str = input("Enter a string: ")
    count_case_letters(test_str)
