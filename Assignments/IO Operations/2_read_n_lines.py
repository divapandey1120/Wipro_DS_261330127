import os

filename = input("Enter the path/name of the text file to read: ")
if os.path.exists(filename):
    try:
        n = int(input("Enter the number of lines to read (n): "))
        if n <= 0:
            print("Please enter a positive integer.")
        else:
            with open(filename, 'r', encoding='utf-8') as file:
                print(f"\n--- First {n} lines of '{filename}' ---")
                for i in range(n):
                    line = file.readline()
                    if not line:
                        break
                    print(line, end="")
                print("\n-------------------------------------")
    except ValueError:
        print("Invalid input. n must be an integer.")
    except Exception as e:
        print("An error occurred:", e)
else:
    print(f"File '{filename}' does not exist.")
