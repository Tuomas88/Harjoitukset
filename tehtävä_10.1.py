class Hissi:


    def __init__(self, ylin, alin):

        self.ylin = ylin
        self.alin = alin
        self.nykyinen_kerros = 1
        self.amount_up = 0
        self.amount_down = 0

    def kerros_ylös (self):

        self.nykyinen_kerros += 1
        print("Hissi on nyt kerroksessa " + str(self.nykyinen_kerros))

    def kerros_alas (self):

        self.nykyinen_kerros -= 1
        print("Hissi on nyt kerroksessa " + str(self.nykyinen_kerros))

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


Hissi1 = Hissi(8,1)
Hissi1.siirry_kerrokseen(5)
Hissi1.siirry_kerrokseen(1)