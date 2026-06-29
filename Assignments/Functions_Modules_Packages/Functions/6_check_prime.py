def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

if __name__ == "__main__":
    try:
        val = int(input("Enter an integer: "))
        if is_prime(val):
            print(f"{val} is a prime number.")
        else:
            print(f"{val} is not a prime number.")
    except ValueError:
        print("Invalid input. Please enter a valid integer.")
