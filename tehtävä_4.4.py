import random

def roll_machine ():

    give_random = random.randint(1, 10)
    return give_random

def guess_compare (x, y):

    if x == y:
        return 1
    elif x < y:
        return 2
    else:
        return 3

answer = roll_machine()

guess = True

while guess == True:

    hold_guess = int(input("Arvaa numero 1 ja 10 väliltä: "))
    reply_to_guess = int(guess_compare(hold_guess, answer))
    if reply_to_guess == 1:
        print("Oikein")
        guess = False
    elif reply_to_guess == 2:
        print("Luku on liian pieni")
        guess = True
    else:
        print("Luku on liian suuri")
        guess = True