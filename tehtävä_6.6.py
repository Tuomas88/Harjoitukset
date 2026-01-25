import math

def check_bang_for_buck (a):

    area_of_pie_1 = math.pi * (float(a[0][0]) / 2)**2
    expense_per_1 = float(a[0][1]) / area_of_pie_1 * 100

    area_of_pie_2 = math.pi * (float(a[1][0]) / 2)**2
    expense_per_2 = float(a[1][1]) / area_of_pie_2 * 100

    if expense_per_1 > expense_per_2:
        print("Jälkimmäinen ilmoittamasi pizza on edullisempi.")
    else:
        print("Ensimmäinen ilmoittamasi pizza on edullisempi.")

list_pizza_params = []

hold_1_pizza = input("Ilmoita 1. pizzan halkaisija senttimetreinä sekä pizzan hinta: ")

hold_2_pizza = input("Ilmoita 2. pizzan halkaisija senttimetreinä sekä pizzan hinta: ")

list_pizza_params.append(hold_1_pizza.split())

list_pizza_params.append(hold_2_pizza.split())

check_bang_for_buck(list_pizza_params)