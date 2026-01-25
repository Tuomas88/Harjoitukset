class Hissi:

    numero = 1
    def __init__(self, ylin, alin):

        self.ylin = ylin
        self.alin = alin
        self.nykyinen_kerros = 1
        self.amount_up = 0
        self.amount_down = 0
        self.numero = Hissi.numero
        Hissi.numero += 1

    def kerros_ylös (self):

        self.nykyinen_kerros += 1
        print(str(self.numero) + ". Hissi on nyt kerroksessa " + str(self.nykyinen_kerros))

    def kerros_alas (self):

        self.nykyinen_kerros -= 1
        print(str(self.numero) + ". Hissi on nyt kerroksessa " + str(self.nykyinen_kerros))

    def siirry_kerrokseen(self, x):

        if self.nykyinen_kerros < x:
            for nousut in range(1, (x+1)):
                self.amount_up += 1

            for actual_climb in range(1, self.amount_up):
                Hissi.kerros_ylös(self)
        else:
            for nousut in range(x, (self.nykyinen_kerros+1)):
                self.amount_down += 1

            for actual_descent in range(1, self.amount_down):
                Hissi.kerros_alas(self)


class Talo:

    hissit = []

    def __init__(self, ylin, alin):

        for i in range (1,5):
            Talo.hissit.append(Hissi(ylin, alin))
        self.ylin = ylin
        self.alin = alin

    def aja_hissiä(self, hissin_numero, kerros):

        Talo.hissit[hissin_numero-1].siirry_kerrokseen(kerros)

    def palohälytys (self):

        for hissit in range(len(Talo.hissit)):
            Talo.aja_hissiä(self, hissit-1, 1)


Talo1 = Talo(8, 1)

Talo1.aja_hissiä(3,5)
print("Talon 3. hissin nykyinen kerros on " + str(Talo1.hissit[3-1].nykyinen_kerros) + "krs")
Talo1.aja_hissiä(4,3)
print("Talon 4. hissin nykyinen kerros on " + str(Talo1.hissit[4-1].nykyinen_kerros) + "krs")
Talo1.aja_hissiä(2,6)
print("Talon 2. hissin nykyinen kerros on " + str(Talo1.hissit[2-1].nykyinen_kerros) + "krs")

print("\n\nTalossa on palohälytys!")
Talo1.palohälytys()
print("Talon 3. hissin nykyinen kerros on " + str(Talo1.hissit[3-1].nykyinen_kerros) + "krs")
print("Talon 4. hissin nykyinen kerros on " + str(Talo1.hissit[4-1].nykyinen_kerros) + "krs")
print("Talon 2. hissin nykyinen kerros on " + str(Talo1.hissit[2-1].nykyinen_kerros) + "krs")