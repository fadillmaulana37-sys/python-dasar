# Mendefinisikan class
class Mahasiswa:
    # Atribut class (dimiliki semua object)
    universitas = "Universitas Contoh"

    # Constructor
    def __init__(self, nama, nim):
        self.nama = nama
        self.nim = nim

    # Method
    def perkenalan(self):
        print(f"Halo, saya {self.nama} dengan NIM {self.nim}")

    def info_kampus(self):
        print(f"{self.nama} kuliah di {self.universitas}")


# Membuat object (instance)
mhs1 = Mahasiswa("Dehan", "12345")
mhs2 = Mahasiswa("Budi", "67890")

# Memanggil method
mhs1.perkenalan()
mhs2.perkenalan()
mhs1.info_kampus()

# Mengakses dan mengubah atribut
print("Nama mhs1:", mhs1.nama)
mhs1.nama = "Dehan Fadilla"
print("Nama setelah diubah:", mhs1.nama)

# Atribut class diakses lewat class
print("Universitas:", Mahasiswa.universitas)

# Dua object berdiri sendiri
print("Nama mhs2 tetap:", mhs2.nama)
print("Tipe object:", type(mhs1))