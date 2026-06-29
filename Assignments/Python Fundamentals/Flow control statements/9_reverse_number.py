try:
    num_str = input("Enter a number: ")
    num = int(num_str)

    sign = -1 if num < 0 else 1
    temp = abs(num)
    reversed_num = 0

    while temp > 0:
        digit = temp % 10
        reversed_num = (reversed_num * 10) + digit
        temp //= 10

    reversed_num *= sign
    print(reversed_num)
except ValueError:
    print("Invalid input. Please enter a valid integer.")
