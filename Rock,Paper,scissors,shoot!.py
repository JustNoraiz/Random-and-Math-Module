import random
while True:
    U=(input("Enter a choice, rock, paper or scissors-"))
    b=["rock","paper","scissors"]
    c=random.choice(b)
    print("You chose",U, "computer chose",c)
    if U==c:
        print("It is a tie",U)
    elif U=="rock":
        if c=="scissors":
            print ("You win")
        else:
            print("You lose")
    elif U=="paper":
        if c=="rock":
            print ("You win")
        else:
            print("You lose")
    elif U=="scissors":
        if c=="paper":
            print ("You win")
        else:
            print("You lose")
    break