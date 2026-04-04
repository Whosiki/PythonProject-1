import random

gamestate=1
def gamestateasker():
    while True:
        try:
            ask=int(input("[1] for game | [2] for exit"))
        except ValueError:
            print("Unexpected answer error(Not an int)")
            continue
        if ask==1 or ask==2:
            break
        else:
            print("Unexpected answer error(Not 1 or 2)")
    return ask

while gamestate<2:
    start = input("Input anything to roll the dice: ")
    dicepull1=random.randint(1,6)
    dicepull2=random.randint(1,6)
    sum=dicepull1+dicepull2
    print(f"You rolled {sum} [{dicepull1}][{dicepull2}]")
    if gamestate==1:
        if sum==7 or sum==11:
            print("You won!")
            gamestate = gamestateasker()
        if sum==2 or sum==3 or sum==12:
            print("You Lost...")
            gamestate = gamestateasker()
        else:
            goal = sum
            print(f"Now your goal is {goal}")
            gamestate=0
    elif gamestate==0:
        if sum==goal:
            print("You Won!")
            gamestate = gamestateasker()
        elif sum==7:
            print("You Lost...")
            gamestate = gamestateasker()

