def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

print("Prime numbers between 10 and 99:")
for val in range(10, 100):
    if is_prime(val):
        print(val)
