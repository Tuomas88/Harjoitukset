def re_order_list(x):

    list_odd = []
    for figures in x:
        if int(figures) % 2 == 1:
            list_odd.append(int(figures))
    return list_odd


list_of_figures = []

condition = True

while condition == True:

    hold_figure = input("Ilmoita kokonaisluku. Karsin parittomat pois ja listaan "
    + "alkuperäisen sekä karsitun listan. Paina pelkkä enter niin listaan luvut: ")

    if hold_figure != '':

        list_of_figures.append(hold_figure)
        condition = True

    else:

        print(list_of_figures)
        print(re_order_list (list_of_figures))
        condition = False