import random

gamestate=1
while gamestate<2:
    start = input("Input anything to roll the dice: ")
    dicepull1=random.randint(1,6)
    dicepull2=random.randint(1,6)
    sum=dicepull1+dicepull2
    print(f"You rolled {sum} [{dicepull1}][{dicepull2}]")
    if gamestate==1:
        if sum==7 or sum==11:
            print("You won!")
            gamestate = int(input("[1] for game | [2] for exit"))
        if sum==2 or sum==3 or sum==12:
            print("You Lost...")
            gamestate = int(input("[1] for game | [2] for exit"))
        else:
            goal = sum
            print(f"Now your goal is {goal}")
            gamestate=0
    elif gamestate==0:
        if sum==goal:
            print("You Won!")
            gamestate = int(input("[1] for game | [2] for exit"))
        elif sum==7:
            print("You Lost...")
            gamestate = int(input("[1] for game | [2] for exit"))

