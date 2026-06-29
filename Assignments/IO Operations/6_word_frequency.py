import os
import string

filename = input("Enter the path/name of the text file: ")
if os.path.exists(filename):
    target_word = input("Enter the word to count: ").strip().lower()
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            content = file.read()

        raw_words = content.split()
        count = 0
        for word in raw_words:
            cleaned_word = word.strip(string.punctuation).lower()
            if cleaned_word == target_word:
                count += 1

        print(f"The word '{target_word}' occurs {count} times in the file.")
    except Exception as e:
        print("An error occurred:", e)
else:
    print(f"File '{filename}' does not exist.")
