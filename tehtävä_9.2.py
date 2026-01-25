class Auto:

    speed_current = 0

    def __init__(self,rekisteritunnus, huippunopeus, nopeus_nyt = 0, matka = 0):

        self.rekisteritunnus = rekisteritunnus
        self.huippunopeus = huippunopeus
        self.nopeusNyt = nopeus_nyt
        self.matka = matka

    def kiihdytä (self, nopeuden_muutos):
        self.nopeusNyt = int(nopeuden_muutos)
        if (Auto.speed_current + self.nopeusNyt) <= self.huippunopeus and self.nopeusNyt >= 0:
            #self.nopeusNyt =+ self.nopeusNyt
            Auto.speed_current += self.nopeusNyt
        elif self.nopeusNyt < 0:
            Auto.speed_current += self.nopeusNyt
            if Auto.speed_current < 0:
                Auto.speed_current = 0
        else:
            Auto.speed_current = self.huippunopeus

auto1 = Auto("ABC_123", 142)

print("Rekisteritunnus: " + auto1.rekisteritunnus + "\nHuippunopeus: " + str(auto1.huippunopeus) +
      "\nTämänhetkinen nopeus: " + str(auto1.nopeusNyt) + "\nKuljettu matka: " + str(auto1.matka))

auto1.kiihdytä(30)
auto1.kiihdytä(70)
auto1.kiihdytä(50)
print("Nopeus kiihdytysten jälkeen: " + str(auto1.speed_current) + "km/h")

auto1.kiihdytä(-200)
print("Nopeus jarrutuksen jälkeen: " + str(auto1.speed_current) + "km/h")