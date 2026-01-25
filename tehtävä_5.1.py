import random

def roll_dice(x):

    total = 0
    for rolls in range(1, x+1):

        result = random.randint(1,6)
        total += result
        print(result)
    print(total)

number_of_rolls = int(input("Ilmoita kuinka monta noppaa haluat minun heittävän: "))

roll_dice(number_of_rolls)