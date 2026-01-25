def five_largest (x):

    x.sort(reverse=True)
    if len(x) >= 5:
        for num in x[:5]:
            print(num)
    else:
        for num in x[:]:
            print(num)

def input_is_number(x):
    try:
        float_conv = float(x)
        return float_conv
    except ValueError:
        return x


main_list = []

condition = True

while condition == True:

    input_figures = input("Ilmoita luku tai lopeta enterillä: ")

    if input_figures != "":

        input_we_use = input_is_number(input_figures)
        main_list.append(input_we_use)
        condition = True

    else:

        five_largest(main_list)
        condition = False