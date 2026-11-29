class RekeningBank:
    def __init__(self, pemilik, saldo):
        self.pemilik = pemilik      # public
        self._cabang = "Subang"     # protected (konvensi)
        self.__saldo = saldo        # private

    # Getter
    def get_saldo(self):
        return self.__saldo

    # Setter dengan validasi
    def setor(self, jumlah):
        if jumlah > 0:
            self.__saldo += jumlah
            print(f"Setor {jumlah} berhasil")
        else:
            print("Jumlah setor harus lebih dari 0")

    def tarik(self, jumlah):
        if 0 < jumlah <= self.__saldo:
            self.__saldo -= jumlah
            print(f"Tarik {jumlah} berhasil")
        else:
            print("Saldo tidak cukup atau jumlah tidak valid")


rekening = RekeningBank("Dehan", 100000)
print("Pemilik:", rekening.pemilik)
print("Cabang (protected):", rekening._cabang)
print("Saldo awal:", rekening.get_saldo())

rekening.setor(50000)
rekening.tarik(30000)
rekening.tarik(999999)
print("Saldo akhir:", rekening.get_saldo())

# Atribut private tidak bisa diakses langsung
try:
    print(rekening.__saldo)
except AttributeError as e:
    print("Error:", e)

# Name mangling: tetap bisa diakses lewat nama khusus (tidak disarankan)
print("Lewat name mangling:", rekening._RekeningBank__saldo)


# Memakai @property
class Siswa:
    def __init__(self, nama, nilai):
        self.nama = nama
        self.__nilai = nilai

    @property
    def nilai(self):
        return self.__nilai

    @nilai.setter
    def nilai(self, nilai_baru):
        if 0 <= nilai_baru <= 100:
            self.__nilai = nilai_baru
        else:
            print("Nilai harus 0 sampai 100")


s = Siswa("Budi", 80)
print("Nilai:", s.nilai)
s.nilai = 95
print("Nilai baru:", s.nilai)
s.nilai = 150
print("Nilai tetap:", s.nilai)