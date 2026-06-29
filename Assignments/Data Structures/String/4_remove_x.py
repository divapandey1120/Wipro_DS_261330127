def remove_x(s):
    if not s:
        return s

    if s == 'x':
        return ""

    start = 1 if s[0] == 'x' else 0
    end = -1 if s[-1] == 'x' else len(s)

    if end == -1:
        return s[start:-1]
    else:
        return s[start:]

if __name__ == "__main__":
    input_str = input("Enter a string: ")
    result = remove_x(input_str)
    print("Output:", result)
