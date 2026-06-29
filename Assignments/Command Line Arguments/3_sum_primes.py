import sys

def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

if len(sys.argv) != 11:
    print(f"Usage: python 3_sum_primes.py <10 integers>")
    print(f"Provided: {len(sys.argv) - 1} arguments.")
    sys.exit(1)

prime_sum = 0
for arg in sys.argv[1:]:
    try:
        val = int(arg)
        if is_prime(val):
            prime_sum += val
    except ValueError:
        print(f"Error: Argument '{arg}' is not a valid integer.")
        sys.exit(1)

print(prime_sum)
