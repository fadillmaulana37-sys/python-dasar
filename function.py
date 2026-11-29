# Fungsi sederhana tanpa parameter
def sapa():
    print("Halo dari fungsi!")

sapa()


# Fungsi dengan parameter dan return
def luas_persegi_panjang(panjang, lebar):
    return panjang * lebar

print("Luas:", luas_persegi_panjang(5, 3))


# Parameter dengan nilai default
def perkenalan(nama, kota="Subang"):
    print(f"Halo, saya {nama} dari {kota}")

perkenalan("Dehan")
perkenalan("Budi", "Bandung")


# Keyword argument
perkenalan(kota="Jakarta", nama="Sari")


# *args: jumlah argumen bebas
def jumlahkan(*angka):
    return sum(angka)

print("Jumlah:", jumlahkan(1, 2, 3, 4, 5))


# **kwargs: argumen berbentuk key=value
def tampilkan_data(**data):
    for kunci, nilai in data.items():
        print(kunci, "=", nilai)

tampilkan_data(nama="Dehan", umur=17)


# Fungsi lambda
kuadrat = lambda x: x ** 2
print("Kuadrat 6:", kuadrat(6))


# Scope variabel
x = 10

def ubah_lokal():
    x = 99
    print("x di dalam fungsi:", x)

ubah_lokal()
print("x di luar fungsi:", x)