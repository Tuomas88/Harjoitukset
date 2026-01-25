def conversion_func (x):

    result = float(x) * 3.785
    return result

condition = True

while condition == True:

    amount_of_gallons = input("Ilmoita gallonat ja muunnan litroiksi. Miinus luvulla lopetan: ")
    amount_of_litres = conversion_func(amount_of_gallons)
    if amount_of_litres > -1:
        print(amount_of_litres)
        condition = True
    else:
        condition = False