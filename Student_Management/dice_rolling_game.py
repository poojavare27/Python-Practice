#Rolling dice guessing

# import random

# while True:
#     choice = input("Rolling dice? (y/n): ").lower()
#     if choice == "y":
#         dice1 = random.randint(1, 6)
#         dice2 = random.randint(1, 6)
#         print(f"({dice1}, {dice2})")
#     elif choice == "n":
#         print("thank you for playing")
#         break
#     else:
#         print("invalid option")


#Number gueesing game



# import random

# number_to_guess = random.randint(1,1000)

# while True:
#     try:
#         guess = int(input("Enter your guess number: "))
#         if guess < number_to_guess:
#             print("Too Low!")
#         elif guess > number_to_guess:
#             print("Too High!")
#         else:
#             print("Congratulation you guess number right")
#             break
#     except ValueError:
#         print("Please enter valid number!")


#rock_paper_scissor

# import random


# emojis = {'r' : '🛘', 's' : '✂️' , 'p' : '📃' }
# choices = ["r","p","s"]

# while True:
#     user_choice = input("Rock , paper , or scissors? (r/p/s):  ").lower()
#     if user_choice not in choices:
#         print("invalid choice!")
#         continue

#     computer_choice = random.choice(choices)
#     print(f"you chose {emojis[user_choice]}") 
#     print(f"computer chose {emojis[computer_choice]}")

#     if user_choice == computer_choice:
#         print("Tie!")
#     elif (
#         (user_choice == "r" and computer_choice == "s") or 
#         (user_choice == "s" and computer_choice == "p") or 
#         (user_choice == "p" and computer_choice == "r" )) :
#         print("You win")
#     else:
#         print("You lose!")

#     should_continue = input("Continue ? (y/n): ").lower()
#     if should_continue == "n":
#         print("thak you for playing with us😊")
#         break

import random

emojis = {'r' : '🛘', 's' : '✂️' , 'p' : '📃' }
choices = ["r","p","s"]

while True:
    user_choice = input("Rock,paper,scossors? (r/p/s): ").lower()
    if user_choice not in choices:
        print("Invalid choice!")

    computer_choice = random.choice(choices)
    print(f'you chose {emojis[user_choice]}')
    print(f'computer chose {emojis[computer_choice]}')

    if user_choice == computer_choice:
        print("Tie!")
    elif (
       (user_choice == 'r' and computer_choice == 's' or
        user_choice == 's' and computer_choice == 'p' or
        user_choice == 'p' and computer_choice == 'r')
    ):
        print("You win!")
    else:
        print("you lose")
    should_continue = input("continue? (y/n): ").lower()
    if should_continue == "n":
        print("thankyou for playing with me ")
        break

        
