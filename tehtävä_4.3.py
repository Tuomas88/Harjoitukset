def input_is_number(x):
    try:
        float_conv = float(x)
        return float_conv
    except ValueError:
        return x

list_of_input = []

condition = True

while condition == True:

    input_figures = input("Seuraava luku tai lopeta enterillä: ")
    if input_figures != "":

        input_we_use = input_is_number(input_figures)
        list_of_input.append(input_we_use)
        condition = True

    else:

        highest_fig = max(list_of_input)
        lowest_fig = min(list_of_input)
        print("Suurin luku on " + str(highest_fig) + " ja pienin luku on " + str(lowest_fig))
        condition = False