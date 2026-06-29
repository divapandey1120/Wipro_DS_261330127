try:
    num_str = input("Enter a number: ")
    num = abs(int(num_str))

    digit_sum = 0
    temp = num

    while temp > 0:
        digit_sum += temp % 10
        temp //= 10

    if num == 0:
        digit_sum = 0

    print(digit_sum)
except ValueError:
    print("Invalid input. Please enter a valid integer.")
