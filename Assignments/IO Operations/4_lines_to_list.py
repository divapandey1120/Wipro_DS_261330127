import os

filename = input("Enter the path/name of the text file: ")
if os.path.exists(filename):
    try:
        lines_list = []
        with open(filename, 'r', encoding='utf-8') as file:
            for line in file:
                lines_list.append(line.rstrip('\r\n'))
        print("\nLines stored in list:")
        print(lines_list)
    except Exception as e:
        print("An error occurred:", e)
else:
    print(f"File '{filename}' does not exist.")
