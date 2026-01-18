def check_year (x):

    hold_year = int(x)
    if hold_year % 4 == 0 or hold_year % 400 == 0:
        return "Vuosi on karkausvuosi."
    else:
        return "Vuosi ei ole karkausvuosi."

year_to_check = input("Ilmoita vuosi. Kerron onko se karkausvuosi: ")

answer = check_year(year_to_check)
print(answer)