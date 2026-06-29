def copy_first_two(s):
    if len(s) < 2:
        return "String length must be >= 2"
    n = len(s)
    first_two = s[:2]
    return first_two * n

if __name__ == "__main__":
    input_str = input("Enter a string (length >= 2): ")
    result = copy_first_two(input_str)
    print("Output:", result)
