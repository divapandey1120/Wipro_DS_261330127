def print_even_numbers(numbers):
    even_list = [num for num in numbers if num % 2 == 0]
    print(even_list)

if __name__ == "__main__":
    sample_list = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    print(f"Sample List: {sample_list}")
    print("Expected Result: ", end="")
    print_even_numbers(sample_list)
