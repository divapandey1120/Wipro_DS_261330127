import name_module

def main():
    name = input("Enter a name: ")

    if name_module.ispalindrome(name):
        print("Yes it is a palindrome.")
    else:
        print("No it is not a palindrome.")

    vowel_count = name_module.count_the_vowels(name)
    print(f"No of vowels: {vowel_count}")

    freq = name_module.frequency_of_letters(name)
    freq_str = ", ".join([f"{char}-{count}" for char, count in freq.items()])
    print(f"Frequency of letters: {freq_str}")

if __name__ == "__main__":
    main()
