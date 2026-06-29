import sys

if len(sys.argv) < 3:
    print("Usage: python 1_sum_args.py <number1> <number2>")
    sys.exit(1)

try:
    num1 = float(sys.argv[1])
    num2 = float(sys.argv[2])
    total_sum = num1 + num2

    if total_sum.is_integer():
        print(int(total_sum))
    else:
        print(total_sum)
except ValueError:
    print("Error: Both arguments must be valid numbers.")
    sys.exit(1)
