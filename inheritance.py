# Class induk (parent)
class Hewan:
    def __init__(self, nama):
        self.nama = nama

    def bersuara(self):
        print(f"{self.nama} mengeluarkan suara")

    def info(self):
        print(f"Saya hewan bernama {self.nama}")


# Class turunan (child)
class Kucing(Hewan):
    def bersuara(self):  # override method
        print(f"{self.nama} berkata: Meong")


class Anjing(Hewan):
    def __init__(self, nama, ras):
        super().__init__(nama)  # memanggil constructor induk
        self.ras = ras

    def bersuara(self):
        print(f"{self.nama} ({self.ras}) berkata: Guk guk")


kucing = Kucing("Tom")
anjing = Anjing("Rex", "Labrador")

kucing.info()       # method warisan
kucing.bersuara()   # method override
anjing.info()
anjing.bersuara()


# Pewarisan bertingkat (multilevel)
class AnjingPemburu(Anjing):
    def berburu(self):
        print(f"{self.nama} sedang berburu")


pemburu = AnjingPemburu("Max", "Beagle")
pemburu.bersuara()
pemburu.berburu()


# Pewarisan ganda (multiple inheritance)
class Terbang:
    def terbang(self):
        print("Bisa terbang")


class Burung(Hewan, Terbang):
    pass


burung = Burung("Beo")
burung.info()
burung.terbang()


# Cek hubungan class
print("Kucing turunan Hewan?", issubclass(Kucing, Hewan))
print("kucing instance Hewan?", isinstance(kucing, Hewan))