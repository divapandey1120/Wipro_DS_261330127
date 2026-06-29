def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

try:
    user_input = input("Enter an integer to check if it's prime: ")
    val = int(user_input)
    if is_prime(val):
        print(f"{val} is a prime number.")
    else:
        print(f"{val} is not a prime number.")
except ValueError:
    print("Error: Invalid input. You must enter a valid integer.")
except Exception as e:
    print(f"Error: An unexpected exception occurred: {e}")
