# Integer (bilangan bulat)
umur = 17
print("Integer:", umur, type(umur))

# Float (bilangan desimal)
tinggi = 165.5
print("Float:", tinggi, type(tinggi))

# String (teks)
nama = "Dehan"
print("String:", nama, type(nama))

# Boolean (True/False)
sudah_lulus = True
print("Boolean:", sudah_lulus, type(sudah_lulus))

# NoneType (tidak ada nilai)
kosong = None
print("None:", kosong, type(kosong))

# Konversi tipe data
angka_teks = "100"
angka = int(angka_teks)
print("Konversi str ke int:", angka + 1)
print("Konversi int ke str:", str(umur) + " tahun")
print("Konversi int ke float:", float(umur))