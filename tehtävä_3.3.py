def test_hemo (x, y):
    figure_to_use = int(y)

    if x == "mies" or x == "MIES":
        reply = ""
        if 195 >= figure_to_use >= 134:
            reply = "Hemoglobiinisi on viitearvojen sisällä."
        elif figure_to_use > 195:
            reply = "Hemoglobiinisi on korkea."
        else:
            reply = "Hemoglobiinisi on alhainen."
        return reply
    elif x == "nainen" or x == "NAINEN":
        reply = ""
        if 175 >= figure_to_use >= 117:
            reply = "Hemoglobiinisi on viitearvojen sisällä."
        elif figure_to_use > 175:
            reply = "Hemoglobiinisi on korkea."
        else:
            reply = "Hemoglobiinisi on alhainen."
        return reply
    else:
        return 0


gender = input("Ilmoita biologinen sukupuolesi: ")
hemo_figure = input("Ilmoita hemoglobiiniarvosi (g/l): ")

answer = test_hemo(gender, hemo_figure)
print(answer)