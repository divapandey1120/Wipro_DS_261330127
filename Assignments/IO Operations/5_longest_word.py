import os
import string

filename = input("Enter the path/name of the text file: ")
if os.path.exists(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            content = file.read()

        raw_words = content.split()
        longest_word = ""

        for word in raw_words:
            cleaned_word = word.strip(string.punctuation)
            if len(cleaned_word) > len(longest_word):
                longest_word = cleaned_word

        if longest_word:
            print(f"The longest word is: '{longest_word}'")
        else:
            print("No words found in the file.")
    except Exception as e:
        print("An error occurred:", e)
else:
    print(f"File '{filename}' does not exist.")
