import random

def cast(x):

    number_to_return = random.randint(1, x)
    return number_to_return

number_of_faces = int(input("Ilmoita kuinka monta pintaa haluat heittämässäni nopassa olevan: "))

state_of_play = True

while state_of_play == True:

    result = cast(number_of_faces)

    if result != number_of_faces:
        print(result)
        state_of_play = True

    else:
        print(result)
        state_of_play = False