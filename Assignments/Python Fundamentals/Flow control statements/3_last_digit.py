def lastDigit(a, b):
    return (a % 10) == (b % 10)

if __name__ == "__main__":
    try:
        val1 = int(input("Enter first non-negative integer: "))
        val2 = int(input("Enter second non-negative integer: "))

        if val1 < 0 or val2 < 0:
            print("Please enter non-negative integers only.")
        else:
            result = lastDigit(val1, val2)
            print(f"lastDigit({val1}, {val2}) -> {str(result).lower()}")
    except ValueError:
        print("Invalid input. Please enter valid integers.")
