filename = input("Enter the file name to open: ")
try:
    with open(filename, 'r', encoding='utf-8') as file:
        content = file.read()
    print("\nFile contents in Title Case:")
    print(content.title())
except FileNotFoundError:
    print(f"Error: The file '{filename}' does not exist.")
except PermissionError:
    print(f"Error: Permission denied when attempting to read '{filename}'.")
except Exception as e:
    print(f"Error: An error occurred while opening/reading the file: {e}")
