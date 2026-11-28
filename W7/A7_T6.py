import random
random.seed(1234)

RPS = ["rock", "paper", "scissor"]

rock = """
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
"""

paper = """
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
"""

scissor = """
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""

ART = [rock, paper, scissor]

bot = "RPS-3PO"

def show_menu():
    print("Options:")
    print("1 - Rock")
    print("2 - Paper")
    print("3 - Scissors")
    print("0 - Quit game")

def check_winner(user_choice, bot_choice):
    if user_choice == bot_choice:
        return "Draw"
    elif((user_choice == 1 and bot_choice == 3) or
        (user_choice == 2 and bot_choice == 1) or
        (user_choice == 3 and bot_choice == 2)):
        return "Winner"
    else:
        return "Loser"

def show_choices(name, user_choice, bot_choice):
    print("Rock! Paper! Scissors! Shoot!\n")
    print("#########################")
    print(f"{name} chose {RPS[user_choice - 1]}.")
    print(ART[user_choice-1])
    print("#########################")
    print(f"{bot} chose {RPS[bot_choice-1]}.")
    print(ART[bot_choice-1])
    print("#########################\n")
    wld = check_winner(user_choice, bot_choice)
    if wld == "Winner":
        print(f"{name} {RPS[user_choice - 1]} beats {bot} {RPS[bot_choice-1]}.\n")
    elif wld == "Loser":
        print(f"{bot} {RPS[bot_choice-1]} beats {name} {RPS[user_choice - 1]}.\n")
    else:
        print(f"Draw! Both players chose {RPS[user_choice - 1]}.\n")
    return wld

def main():
    print("Program starting.")
    print("Welcome to the rock-paper-scissors game!")
    name = input("Insert player name: ").capitalize()
    print(f"Welcome {name}!")
    print(f"Your opponent is {bot}.")
    print("Game starts...\n")
    while True:
        show_menu()
        user_choice = int(input("Your choice: "))
        if user_choice == 0: break
        bot_choice = random.randint(1, 3)
        show_choices(name, user_choice, bot_choice)
    result = show_choices(name, user_choice, bot_choice)
    

main()