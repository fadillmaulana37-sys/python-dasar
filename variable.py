# Deklarasi variabel
nama = "Dehan"
umur = 17
tinggi = 165.5
print("Nama:", nama)
print("Umur:", umur)
print("Tinggi:", tinggi)

# Mengubah nilai variabel
umur = 18
print("Umur setelah diubah:", umur)

# Variabel boleh berganti tipe (dynamic typing)
data = 10
print(data, type(data))
data = "sepuluh"
print(data, type(data))

# Assignment berganda
x = y = z = 0
print("x, y, z:", x, y, z)

# Beberapa variabel sekaligus
a, b, c = 1, 2, 3
print("a, b, c:", a, b, c)

# Menukar nilai dua variabel
a, b = b, a
print("Setelah ditukar a, b:", a, b)

# Aturan penamaan: huruf/underscore di awal, snake_case
nama_lengkap = "Dehan Fadilla"
_rahasia = "variabel diawali underscore"
print(nama_lengkap, "|", _rahasia)

# Melihat alamat memori variabel
print("ID variabel umur:", id(umur))