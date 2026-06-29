import os

filename = input("Enter the path/name of the text file to read: ")
if os.path.exists(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            content = file.read()
            print("\n--- File Content ---")
            print(content)
            print("--------------------")
    except Exception as e:
        print("An error occurred while reading the file:", e)
else:
    print(f"File '{filename}' does not exist.")
