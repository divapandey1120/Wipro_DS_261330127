def sort_colors(color_sequence):
    colors_list = color_sequence.split('-')

    colors_list.sort()

    return '-'.join(colors_list)

if __name__ == "__main__":
    input_sequence = input("Enter hyphen-separated colors: ")

    sorted_sequence = sort_colors(input_sequence)

    print(sorted_sequence)
