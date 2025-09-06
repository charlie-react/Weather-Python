import random
import sys

def gmn(name="PlayerOne"):
    startinfo = input(f"Hello {name}, please enter 1,2 or 3:\n")
    computer_choice = random.choice(["1","2","3"])
    computer_choice_real = int(computer_choice)
   
    
    try:
        startinforeal = int(startinfo)
    except ValueError:
        print(f"Invalid input, {name}. Please enter a number (1, 2, or 3).")
        return gmn(name)
    if startinforeal not in (1,2,3):
      return gmn(name)
    def decide_winner():
        nonlocal computer_choice_real
        nonlocal startinforeal
        nonlocal name
        
        if startinforeal == computer_choice_real:
            print(f"I chose {computer_choice_real} too, you win, {name}!🎉\n") 
        else:
            print(f"You guessed wrong this time {name}, I chose {computer_choice_real}.You lost 😢\n")
        def play_again():
            nonlocal name
            while True:
                play_again_prompt =input(f"Do you want to play again, {name}?\nEnter y for Yes or n for No: ") 
                if play_again_prompt.lower() =="y":
                    return gmn(name)
                elif play_again_prompt.lower() =="n":
                    print(f"Nice playing with you {name}. See you next time!")
                    sys.exit(f"Bye {name}")
                else:
                    print(f"Please enter a valid input")
                
        play_again()   
    decide_winner()   


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="This is a CLI for a personalized game experience"
    )

    parser.add_argument(
        "-n","--name",metavar="name",required=True,help="You need to provide a name"
    )

    args = parser.parse_args()

    gmn(args.name)
# import random
# import sys

# def gmn(name="PlayerOne"):
#     while True:
#         startinfo = input(f"Hello {name}, please enter a number (1, 2, or 3):\n")

#         # validate input
#         if not startinfo.isdigit():
#             print(f"Invalid input, {name}. Please enter a number (1, 2, or 3).\n")
#             continue

#         startinforeal = int(startinfo)
#         if startinforeal not in (1, 2, 3):
#             print(f"Invalid number, {name}. Please choose 1, 2, or 3.\n")
#             continue

#         # computer choice
#         computer_choice_real = random.choice([1, 2, 3])

#         # decide winner
#         if startinforeal == computer_choice_real:
#             print(f"I chose {computer_choice_real} too — you win, {name}! 🎉\n")
#         else:
#             print(f"You guessed wrong, {name}. I chose {computer_choice_real}. You lost 😢\n")

#         # play again?
#         while True:
#             play_again_prompt = input(f"Do you want to play again, {name}? (y/n): ").lower()
#             if play_again_prompt == "y":
#                 break   # restart loop
#             elif play_again_prompt == "n":
#                 print(f"Nice playing with you {name}. See you next time!")
#                 sys.exit(f"Bye {name}")
#             else:
#                 print("Invalid input. Please type 'y' or 'n'.\n")

# # Example run
# gmn("Dave")
