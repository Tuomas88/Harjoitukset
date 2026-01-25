def return_list_sum(x):

    total = 0
    for numbers in x[:]:
        total += int(numbers)
    return total

list_of_figures = []

condition = True

while condition == True:

    hold_figure = input("Ilmoita kokonaisluku. Paina pelkkä enter niin listaan luvut: ")

    if hold_figure != '':

        list_of_figures.append(hold_figure)
        condition = True

    else:
        final_total = return_list_sum (list_of_figures)
        print(final_total)
        condition = False
