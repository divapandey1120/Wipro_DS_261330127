filename = input("Enter the path/name of the text file to append to: ")
text_to_append = input("Enter the text you want to append: ")

try:
    with open(filename, 'a', encoding='utf-8') as file:
        file.write(text_to_append + "\n")
    print(f"Successfully appended text to '{filename}'.")
except Exception as e:
    print("An error occurred while writing to the file:", e)
