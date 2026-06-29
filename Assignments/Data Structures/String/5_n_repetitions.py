def repeat_last_n(s, n):
    if n == 0:
        return ""
    last_n = s[-n:]
    return last_n * n

if __name__ == "__main__":
    input_str = input("Enter a string: ")
    try:
        n = int(input("Enter number of repetitions (n): "))
        if 0 <= n <= len(input_str):
            result = repeat_last_n(input_str, n)
            print("Output:", result)
        else:
            print(f"n must be between 0 and {len(input_str)} (length of the string).")
    except ValueError:
        print("Invalid input. n must be an integer.")
