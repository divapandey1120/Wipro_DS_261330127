numbers = [12, -5, 0, 45, -99, 8, 54, -1, 33, -7]
print("The list has 10 elements.")

try:
    index_str = input("Enter an index (0 to 9): ")
    index = int(index_str)

    value = numbers[index]

    if value > 0:
        print(f"Value at index {index} is {value}, which is Positive.")
    elif value < 0:
        print(f"Value at index {index} is {value}, which is Negative.")
    else:
        print(f"Value at index {index} is {value}, which is Zero.")

except IndexError:
    print("Error: Index out of bounds. Please enter an index between 0 and 9.")
except ValueError:
    print("Error: Invalid index. Please enter a valid integer.")
except Exception as e:
    print(f"Error: An unexpected error occurred: {e}")
