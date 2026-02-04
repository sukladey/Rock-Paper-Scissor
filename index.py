import random
item_list = ['Rock','Paper','Scissor']

user_choice = input("Enter your move = Rock,Paper,Scissor = ")
comp_choice = random.choice(item_list)

print(f"User choice = {user_choice},Computer choice = {comp_choice}")
if user_choice == comp_choice:
    print("Both chooses same: = match tie")
elif user_choice == "Rock":
    if comp_choice == "Paper":
        print("Computer Win = Paper cover Rock")
    else:
        print("User win = Rock smashes Scissor")
elif user_choice == "Paper":
    if comp_choice == "Scissor":
        print("Computer win = Scissor cut Paper")
    else:
        print("User Win = Paper cover Rock")
elif user_choice == "Scissor":
    if comp_choice == "Paper":
        print("User win = Scissor cut paper")
    else:
        print("Computer win = Rock smashes Scissor")
