
# Bab 14: Polymorphism Python

class Hewan:
    def suara(self):
        print("Hewan mengeluarkan suara")


class Kucing(Hewan):
    def suara(self):
        print("Meong...")


class Anjing(Hewan):
    def suara(self):
        print("Guk guk...")


class Sapi(Hewan):
    def suara(self):
        print("Mooo...")


# Membuat objek
kucing = Kucing()
anjing = Anjing()
sapi = Sapi()

# Polymorphism
daftar_hewan = [kucing, anjing, sapi]

for hewan in daftar_hewan:
    hewan.suara()
