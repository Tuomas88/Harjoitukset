def in_kgs(x, y, z):

    luo_paino = 13.3
    nau_paino = luo_paino * 32
    lei_paino = nau_paino * 20

    luo_total = x * luo_paino
    nau_total = y * nau_paino
    lei_total = z * lei_paino

    total_all = luo_total + nau_total + lei_total
    in_kilograms = int(total_all / 1000)
    return in_kilograms

def remainder_gs(x, y, z):

    luo_paino = 13.3
    nau_paino = luo_paino * 32
    lei_paino = nau_paino * 20

    luo_total = x * luo_paino
    nau_total = y * nau_paino
    lei_total = z * lei_paino

    total_all = luo_total + nau_total + lei_total
    remainder_grams = total_all % 1000
    return remainder_grams

L = input("Ilmoita kuinka monta leiviskää: ")
N = input("Ilmoita kuinka monta naulaa: ")
LU = input("Ilmoita kuinka monta luotia: ")

print("Massa nykymittojen mukaan: " + "\n" + str(in_kgs(float(LU), float(N), float(L))) + " kilogrammaa ja " +
      str(round(remainder_gs(float(LU), float(N), float(L)), 3)) + " grammaa.")