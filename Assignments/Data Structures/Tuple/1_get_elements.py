my_tuple = (10, 20, 30, 40, 50, 60, 70, 80)
print("Tuple:", my_tuple)

if len(my_tuple) >= 4:
    print("4th element from first:", my_tuple[3])
    print("4th element from last:", my_tuple[-4])
else:
    print("Tuple is too short.")
