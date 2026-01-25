class Julkaisu:

    def __init__(self, name_given):

        self.nimi = name_given

    def tulosta_tiedot(self):

        print("\n" + self.nimi)

class Kirja(Julkaisu):

    def __init__(self, title, author, pages):

        super().__init__(title)
        self.kirjailija = author
        self.sivu_määrä = pages

    def tulosta_tiedot(self):

        super().tulosta_tiedot()
        print(self.kirjailija + "\n" + str(self.sivu_määrä) + " sivua")

class Lehti(Julkaisu):

    def __init__(self, title, editor_chief):

        super().__init__(title)
        self.päätoimittaja = editor_chief

    def tulosta_tiedot(self):

        super().tulosta_tiedot()
        print(self.päätoimittaja +"\n")

julkaisut = []
julkaisut.append(Kirja("Hytti n:o 6", "Rosa Liksom", 200))
julkaisut.append(Lehti("Aku Ankka", "Aki Hyyppä"))

for publ in julkaisut:
    publ.tulosta_tiedot()