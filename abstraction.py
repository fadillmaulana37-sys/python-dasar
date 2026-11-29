
# Bab 15: Abstraction Python

from abc import ABC, abstractmethod


class Hewan(ABC):

    @abstractmethod
    def suara(self):
        pass

    @abstractmethod
    def bergerak(self):
        pass


class Kucing(Hewan):

    def suara(self):
        print("Meong...")

    def bergerak(self):
        print("Kucing berjalan dengan empat kaki")


class Burung(Hewan):

    def suara(self):
        print("Cuit cuit...")

    def bergerak(self):
        print("Burung terbang menggunakan sayap")


# Membuat objek
kucing = Kucing()
burung = Burung()

# Menjalankan method
kucing.suara()
kucing.bergerak()

print()

burung.suara()
burung.bergerak()
