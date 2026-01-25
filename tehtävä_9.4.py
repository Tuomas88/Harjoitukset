import random


class Auto:

    count = 1

    def __init__(self,rekisteritunnus, huippunopeus):

        self.rekisteritunnus = rekisteritunnus = "ABC-" + str(Auto.count)
        self.huippunopeus = huippunopeus = random.randint(100, 200)
        self.nopeusNyt = 0.8 * huippunopeus
        self.matka = 0
        Auto.count += 1


    def kulje (self, kesto):

        self.matka += self.nopeusNyt * int(kesto)


    def kiihdytä (self, nopeuden_muutos):

        self.nopeusNyt += int(nopeuden_muutos)
        if self.nopeusNyt < 100:
                self.nopeusNyt = 100
        elif self.nopeusNyt > self.huippunopeus:
            self.nopeusNyt = self.huippunopeus


autot = []

for cars in range(1, 11):
    autot.append(Auto(cars, cars))

winner = ""
kierrokset = 0

condition = True

while condition == True:

    for cars in autot:

        cars.kiihdytä(random.randint(-10, 15))

        cars.kulje(1)

        if cars.matka >= 10000:
            winner = cars.rekisteritunnus
            condition = False
            break
        else:
            condition = True

    kierrokset += 1

print("\n\nKilpailun voittaja on " + winner + "\n\n")

for cars in autot:

    print(cars.rekisteritunnus + "\n - Huippunopeus: " + str(cars.huippunopeus) +
          "km/h" + "\n - Kuljettu matka: " + str(round(cars.matka, 2)) + "km" +
          "\n - Keskinopeus per tunti: " + str(round(cars.matka / kierrokset, 2)) + "km/h\n")

