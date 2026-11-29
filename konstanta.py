# Konvensi konstanta: nama HURUF_BESAR
PI = 3.14159
GRAVITASI = 9.8
NAMA_APLIKASI = "Belajar Python"
MAKS_PERCOBAAN = 3

print("PI:", PI)
print("Gravitasi:", GRAVITASI)
print("Aplikasi:", NAMA_APLIKASI)
print("Maks percobaan:", MAKS_PERCOBAAN)

# Memakai konstanta dalam perhitungan
jari_jari = 7
luas = PI * jari_jari ** 2
print("Luas lingkaran:", luas)

# Python tidak mencegah perubahan, itu hanya kesepakatan
# MAKS_PERCOBAAN = 5   <- secara teknis bisa, tapi tidak disarankan

# Konstanta bawaan dari modul math
import math
print("math.pi:", math.pi)
print("math.e:", math.e)

# Konstanta bertipe tuple (tidak bisa diubah)
HARI = ("Senin", "Selasa", "Rabu")
print("Hari:", HARI)

# Enum untuk kumpulan konstanta
from enum import Enum

class Warna(Enum):
    MERAH = 1
    HIJAU = 2
    BIRU = 3

print("Warna.MERAH:", Warna.MERAH)
print("Nilai:", Warna.MERAH.value)