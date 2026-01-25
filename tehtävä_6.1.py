import random

def cast():

    number_to_return = random.randint(1, 6)
    return number_to_return

state_of_play = True

while state_of_play == True:

    result = cast()

    if result != 6:
        print(result)
        state_of_play = True

    else:
        print(result)
        state_of_play = False