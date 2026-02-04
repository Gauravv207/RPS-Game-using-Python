import random
item_list=["rock", "paper", "scissor"]

user= input("enter your choice = rock, paper, scissor: ")
computer= random.choice(item_list)

print(f"user choioce={user}, computer choice={computer}")



if user == computer:
    print('match is tie')
elif user == "rock":
    if computer=="paper":
        print("paper covers rock = computer win")
    else:
        print("rock smashes scissor = you win")
elif user == "paper":
    if computer=="scissor":
        print("scissor cuts paper = coputer win ")
    else:
        print("paper covers rock = you win")
elif user == "scissor":
    if computer=="paper":
        print("scissor cuts paper =  you win")
    else:
        print('rock smashes scissor = computer win')

