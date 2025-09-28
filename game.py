import random

'''
1 for Rock
-1 for Paper 
0 for Scissors
'''

# Computer choice
computer = random.choice([-1, 0, 1])

# User input
youstr = input("Enter your choice (r for Rock, p for Paper, s for Scissors): ")
youDict = {"r": 1, "p": -1, "s": 0}
reverseDict = {1: "Rock", -1: "Paper", 0: "Scissors"}

# Get user choice safely
you = youDict.get(youstr)

if you is None:
    print("Something went wrong!")  # Invalid input
else:
    # Print choices
    print(f"You chose {reverseDict[you]}\nComputer chose {reverseDict[computer]}")

    # Logic
    if computer == you:
        print("It's a draw!")

    elif (computer == 1 and you == -1):   # Rock vs Paper
        print("You win!")

    elif (computer == 1 and you == 0):    # Rock vs Scissors
        print("You lose!")

    elif (computer == -1 and you == 1):   # Paper vs Rock
        print("You lose!")

    elif (computer == -1 and you == 0):   # Paper vs Scissors
        print("You win!")

    elif (computer == 0 and you == 1):    # Scissors vs Rock
        print("You win!")

    elif (computer == 0 and you == -1):   # Scissors vs Paper
        print("You lose!")

    else:
        print("Something went wrong!")
