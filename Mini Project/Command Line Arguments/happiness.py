import sys

def calculate_happiness(liked_str, disliked_str, my_str):
    liked_numbers = set(int(x) for x in liked_str.split('-') if x)
    disliked_numbers = set(int(x) for x in disliked_str.split('-') if x)
    my_numbers = [int(x) for x in my_str.split('-') if x]

    happiness = 0
    for num in my_numbers:
        if num in liked_numbers:
            happiness += 1
        elif num in disliked_numbers:
            happiness -= 1

    return happiness

def main():
    if len(sys.argv) < 4:
        print("Usage: python happiness.py <liked_numbers> <disliked_numbers> <my_numbers>")
        sys.exit(1)

    try:
        liked_str = sys.argv[1]
        disliked_str = sys.argv[2]
        my_str = sys.argv[3]

        result = calculate_happiness(liked_str, disliked_str, my_str)
        print(result)
    except ValueError:
        print("Error: Arguments must consist of hyphen-separated integers.")
        sys.exit(1)

if __name__ == "__main__":
    main()
