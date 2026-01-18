def choice_cabin (x):
    if x == "A" or x == "a":
        text1 = "A on ikkunallinen hytti autokannen yläpuolella."
        return text1
    elif x == "B" or x == "b":
        text2 = "B on ikkunaton hytti autokannen yläpuolella."
        return text2
    elif x == "C" or x == "c":
        text3 = "C on ikkunaton hytti autokannen alapuolella."
        return text3
    elif x == "LUX" or x == "lux":
        text4 = "LUX on parvekkeellinen hytti yläkannella."
        return text4
    else:
        declaration = "Virheellinen hyttiluokka."
        return declaration


choice = input("Ilmoita hyttiluokka, kerron siitä: ")

answer = choice_cabin(choice)

print(answer)