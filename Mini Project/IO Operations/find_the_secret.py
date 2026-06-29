import os
import string
from collections import Counter

def find_secret_message(filename):
    if not os.path.exists(filename):
        print(f"Error: File '{filename}' does not exist.")
        return

    try:
        with open(filename, 'r', encoding='utf-8') as file:
            lines = file.readlines()

        num_lines = len(lines)
        if num_lines == 0:
            print("Error: The file is empty.")
            return

        if num_lines == 24:
            meeting_time = "12 AM"
        elif num_lines == 12:
            meeting_time = "12 PM"
        elif num_lines > 12:
            meeting_time = f"{num_lines - 12} PM"
        else:
            meeting_time = f"{num_lines} AM"

        word_counts = Counter()
        for line in lines:
            words = line.split()
            for w in words:
                cleaned = w.strip(string.punctuation).lower()
                if cleaned:
                    word_counts[cleaned] += 1

        if not word_counts:
            print("Error: No words found in the file.")
            return

        most_common_word, count = word_counts.most_common(1)[0]
        meeting_place = most_common_word.capitalize() + " Street"

        print(f"Meeting time: {meeting_time}")
        print(f"Meeting place: {meeting_place}")

    except Exception as e:
        print("An error occurred:", e)

if __name__ == "__main__":
    filename = input("Enter the file name: ")
    find_secret_message(filename)
