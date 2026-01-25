def check_creds (x, y):

    if x == "python" and y == "rules":
        return 1

    else:
        return 2


no_entry = True
while no_entry == True:

    counter = 0
    if counter == 5:
        "Liian monta yritystä"
        no_entry = False
    else:
        hold_user = input("Anna käyttäjätunnus: ")
        hold_pass = input("Anna salasana: ")

        result = check_creds(hold_user, hold_pass)

        if result == 1:
            print("Tervetuloa")
            no_entry = False
    
        else:
            print("Pääsy evätty")
            counter = counter + 1
            no_entry = True