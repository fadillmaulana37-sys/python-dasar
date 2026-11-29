# ===== LIST =====
buah = ["apel", "jeruk", "mangga"]
print("List:", buah)
print("Elemen pertama:", buah[0])
print("Elemen terakhir:", buah[-1])

buah.append("pisang")
buah.insert(1, "anggur")
print("Setelah ditambah:", buah)

buah.remove("jeruk")
print("Setelah remove:", buah)
print("Jumlah elemen:", len(buah))
print("Slicing [0:2]:", buah[0:2])

angka = [5, 2, 8, 1]
angka.sort()
print("Setelah sort:", angka)

for b in buah:
    print("Buah:", b)


# ===== TUPLE =====
koordinat = (10, 20)
print("Tuple:", koordinat)
print("x =", koordinat[0], "| y =", koordinat[1])

x, y = koordinat
print("Unpacking:", x, y)
# koordinat[0] = 5   <- error, tuple tidak bisa diubah


# ===== SET =====
warna = {"merah", "hijau", "biru", "merah"}
print("Set (duplikat hilang):", warna)

warna.add("kuning")
warna.discard("hijau")
print("Setelah diubah:", warna)

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print("Union:", a | b)
print("Irisan:", a & b)
print("Selisih:", a - b)
print("3 ada di a?", 3 in a)