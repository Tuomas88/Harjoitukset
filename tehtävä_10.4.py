import random


class Kilpailu:

    autoLista =[]
    count = 1
    winner = ""
    kierrokset = 0

    def __init__(self, nimi, kilometri, auto_lista):

        self.nimi = nimi
        self.kilometriMäärä = kilometri
        for i in range(1, auto_lista):
            auto_to_insert = "Auto" + str(Kilpailu.count)
            auto_to_insert = Auto("","")
            Kilpailu.autoLista.append(auto_to_insert)

    def tunti_kuluu(self):


        for cars in Kilpailu.autoLista:

            cars.kiihdytä(random.randint(-10, 15))

            cars.kulje(1)

            if cars.matka >= self.kilometriMäärä:
                Kilpailu.winner = cars.rekisteritunnus
                Kilpailu.tulosta_tilanne(self)
                hold_truth = Kilpailu.kilpailu_ohi(self, 1)
                return hold_truth

        Kilpailu.kierrokset += 1
        if Kilpailu.kierrokset % 10 == 0:
            Kilpailu.tulosta_tilanne(self)

        hold_truth2 = Kilpailu.kilpailu_ohi(self, 0)
        return hold_truth2

    def tulosta_tilanne (self):

        print("\n\n" + str(Kilpailu.kierrokset) + "h jälkeen kilpailun tilanne on: \n")

        for cars_in_race in Kilpailu.autoLista:

            print("\n" + cars_in_race.rekisteritunnus + "\n - Huippunopeus: " + str(cars_in_race.huippunopeus) +
                  "km/h" + "\n - Kuljettu matka: " + str(round(cars_in_race.matka, 2)) + "km" +
                  "\n - Keskinopeus per tunti: " + str(round(cars_in_race.matka / Kilpailu.kierrokset, 2)) + "km/h\n" +
                  " - Tämänhetkinen nopeus: " + str(round(cars_in_race.nopeusNyt, 2)) + "km/h")


    def kilpailu_ohi (self, zero_or_one):

        if zero_or_one == 1:
            return True
        else:
            return False


class Auto:

    count_cars = 1

    def __init__(self,rekisteritunnus, huippunopeus):

        self.rekisteritunnus = rekisteritunnus = "ABC-" + str(Auto.count_cars)
        self.huippunopeus = huippunopeus = random.randint(100, 200)
        self.nopeusNyt = 0.8 * huippunopeus
        self.matka = 0
        Auto.count_cars += 1


    def kulje (self, kesto):

        self.matka += self.nopeusNyt * int(kesto)


    def kiihdytä (self, nopeuden_muutos):

        self.nopeusNyt += int(nopeuden_muutos)
        if self.nopeusNyt < 100:
                self.nopeusNyt = 100
        elif self.nopeusNyt > self.huippunopeus:
            self.nopeusNyt = self.huippunopeus


Romuralli = Kilpailu("Suuri romuralli", 8000, 10)

condition = True

while condition == True:

    state_of_race = Romuralli.tunti_kuluu()
    if state_of_race == True:
        condition = False
    else:
        condition = True

print("\n\nKilpailun voittaja on " + Kilpailu.winner + "\n\n" +
      "Kilpailuun kului " + str(Kilpailu.kierrokset) + " tuntia")