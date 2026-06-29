def sum_of_list(numbers):
    total = 0
    for num in numbers:
        total += num
    return total

if __name__ == "__main__":
    sample_list = (8, 2, 3, 0, 7)
    result = sum_of_list(sample_list)
    print(f"Sample List: {sample_list}")
    print(f"Expected Output: {result}")
