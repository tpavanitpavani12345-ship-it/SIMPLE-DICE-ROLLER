import random

print("Simple Dice Roller")

while True:
    roll = input("Roll the dice? (yes/no): ")

    if roll.lower() == "yes":
        print("You rolled:", random.randint(1, 6))
    else:
        print("Thank you!")
        break