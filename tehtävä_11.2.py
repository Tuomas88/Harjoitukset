import random

class Auto:

    count_of_rounds = 1

    def __init__(self,rekisteritunnus, huippunopeus):

        self.rekisteritunnus = rekisteritunnus
        self.huippunopeus = huippunopeus
        self.nopeusNyt = 0.8 * huippunopeus
        self.matka = 0


    def kulje (self, kesto):

        cars.kiihdytä(random.randint(-10, 15))
        self.matka += self.nopeusNyt * int(kesto)
        Auto.count_of_rounds += 1

    def kiihdytä (self, nopeuden_muutos):

        self.nopeusNyt += int(nopeuden_muutos)
        if self.nopeusNyt < 100:
                self.nopeusNyt = 100
        elif self.nopeusNyt > self.huippunopeus:
            self.nopeusNyt = self.huippunopeus

class Sähköauto (Auto):

    def __init__(self, rekisteritunnus, huippunopeus, capacity):

        super().__init__(rekisteritunnus, huippunopeus)
        self.akku_kapasiteetti = capacity

class Polttomoottoriauto (Auto):

    def __init__(self, rekisteritunnus, huippunopeus, tank_capacity):

        super().__init__(rekisteritunnus, huippunopeus)
        self.tankin_kapsiteetti = tank_capacity

autot = []

autot.append(Sähköauto("ABC-15", 180 , 52.5 ))
autot.append(Polttomoottoriauto("ACD-123", 165, 32.3))

for cars in autot:

    cars.kulje(3)

for cars in autot:

    print(cars.rekisteritunnus + "\n - Huippunopeus: " + str(cars.huippunopeus) +
          "km/h" + "\n - Kuljettu matka: " + str(round(cars.matka, 2)) + "km" +
          "\n - Keskinopeus per tunti: " + str(round(cars.matka / Auto.count_of_rounds, 2)) + "km/h\n")