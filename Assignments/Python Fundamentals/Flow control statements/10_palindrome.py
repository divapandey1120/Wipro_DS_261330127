try:
    num_str = input("Enter a number: ")
    num = int(num_str)

    temp = abs(num)
    reversed_num = 0
    while temp > 0:
        digit = temp % 10
        reversed_num = (reversed_num * 10) + digit
        temp //= 10

    if num >= 0 and num == reversed_num:
        print(f"{num_str} is a palindrome.")
    else:
        print(f"{num_str} is not a palindrome.")
except ValueError:
    print("Invalid input. Please enter a valid integer.")
