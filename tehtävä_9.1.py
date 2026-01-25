class Auto:

    def __init__(self,rekisteritunnus, huippunopeus, nopeus_nyt = 0, matka = 0):

        self.rekisteritunnus = rekisteritunnus
        self.huippunopeus = huippunopeus
        self.nopeusNyt = nopeus_nyt
        self.matka = matka


auto1 = Auto("ABC_123", 142)

print("Rekisteritunnus: " + auto1.rekisteritunnus + "\nHuippunopeus: " + str(auto1.huippunopeus) +
      "\nTämänhetkinen nopeus: " + str(auto1.nopeusNyt) + "\nKuljettu matka: " + str(auto1.matka))