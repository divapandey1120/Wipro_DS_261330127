import os

def process_purchase():
    filename = input("Enter the file name: ")

    if not filename.endswith(".txt"):
        filename += ".txt"

    try:
        with open(filename, 'r', encoding='utf-8') as file:
            lines = file.readlines()

        num_purchased = 0
        num_free = 0
        total_amount = 0.0
        discount = 0.0

        for line_num, line in enumerate(lines, 1):
            line = line.strip()
            if not line:
                continue

            parts = line.split()
            if len(parts) < 2:
                raise ValueError(f"Line {line_num} is not in the correct 'Item Price' format: '{line}'")

            item = " ".join(parts[:-1])
            value = parts[-1]

            if item.lower() == "discount":
                try:
                    discount = float(value)
                except ValueError:
                    raise ValueError(f"Line {line_num}: Invalid discount value '{value}'. Must be a number.")
            elif value.lower() == "free":
                num_free += 1
            else:
                try:
                    price = float(value)
                    total_amount += price
                    num_purchased += 1
                except ValueError:
                    raise ValueError(f"Line {line_num}: Invalid price/value '{value}' for item '{item}'. Must be a number or 'Free'.")

        final_amount = total_amount - discount

        def to_printable(val):
            return int(val) if val.is_integer() else val

        print(f"No of items purchased: {num_purchased}")
        print(f"No of free items: {num_free}")
        print(f"Amount to pay: {to_printable(total_amount)}")
        print(f"Discount given: {to_printable(discount)}")
        print(f"Final amount paid: {to_printable(final_amount)}")

    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
    except ValueError as ve:
        print(f"Value Error: {ve}")
    except PermissionError:
        print(f"Error: Permission denied when opening '{filename}'.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    process_purchase()
