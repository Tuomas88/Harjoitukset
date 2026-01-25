list_of_names = set()

condition = True

while condition == True:

    name_to_forward = input("Ilmoita nimi tai paina pelkkä enter: ")

    if name_to_forward != "":

        if name_to_forward not in list_of_names:
            list_of_names.add(name_to_forward)
            print("Uusi nimi")
            condition = True
        else:
            list_of_names.add(name_to_forward)
            print("Aiemmin syötetty nimi")
            condition = True

    else:

        condition = False


for name in list_of_names:
    print(name)