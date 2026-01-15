def add (x, y, z):
    add_hold = x + y + z
    return add_hold
def product(x, y, z):
    product_hold = x * y * z
    return product_hold
def average(x, y, z):
    list_for_count = [x, y, z]
    average_hold = (x + y + z) / len(list_for_count)
    return average_hold

hold_int_whole = input("Ilmoita kolme kokonaislukua: ")
int_hold_tuple = tuple(map(int, hold_int_whole.split()))
all_3_ints = (int(int_hold_tuple[0]), int(int_hold_tuple[1]), int(int_hold_tuple[2]))

summa = add(*all_3_ints)
tulos = product(*int_hold_tuple)
keskiarvo = average(*int_hold_tuple)

print("Numeroiden summa on: " + str(summa) + "\n" + "Numeroiden tulos on: " + str(tulos) + "\n"
      + "Numeroiden keskiarvo on " + str(keskiarvo))