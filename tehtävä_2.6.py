import random

def first_rand_rolls ():

    list_of_rolls = []
    for rolls in range(1, 5, 1):
        list_of_rolls.append(random.randint(1, 6))
    return list_of_rolls

def second_rand_rolls ():
    list_of_rolls = []
    for rolls in range(1, 4, 1):
        list_of_rolls.append(random.randint(0, 9))
    return list_of_rolls


four_digit_code = first_rand_rolls()
three_digit_code = second_rand_rolls()

print(four_digit_code)
print(three_digit_code)