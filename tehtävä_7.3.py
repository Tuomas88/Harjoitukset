codes_dict = {}

def add():

    key1 = input("Ilmoita lentoaseman tunnus: ")
    info1 = input("Ilmoita lentoaseman nimi: ")
    codes_dict.update({key1 : info1})
    print("\n")

def search():

    capture_code = input("Ilmoita lentoaseman tunnus: ")
    output_info = codes_dict[capture_code]
    print(output_info)
    print("\n")

condition = True
while condition == True:

    input_for_use = input("Jos haluat lisätä lentoaseman, paina 1 ja enter.\n" +
                        "Jos haluat hakea lentoaseman, paina 2 ja enter.\n" +
                        "Jos haluat lopettaa, paina pelkkä enter: ")

    print("\n")

    if input_for_use == "1":

        add()

    elif input_for_use == "2":

        search()

    elif input_for_use == "":

        condition = False

print("Hyvää päivänjatkoa.")