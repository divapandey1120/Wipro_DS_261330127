try:
    distance = float(input("How far would you like to travel in miles? "))
    if distance < 3:
        vehicle = "Bicycle"
    elif distance < 300:
        vehicle = "Motor-Cycle"
    else:
        vehicle = "Super-Car"
    print(f"I suggest {vehicle} to your destination")
except ValueError:
    print("Invalid input")
