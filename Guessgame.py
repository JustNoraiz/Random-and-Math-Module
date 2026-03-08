import random
number=random.randint(0,9)
print("I will generate a number from 0 to 9 and you have to guess the correct number")
while True:
    guess=int(input("Give me your best guess"))
    if number==guess:
        print("You won the mini-game the correct number was",number)
        break
    else:
        print("Your guess is not correct")