# Membuat dictionary
siswa = {"nama": "Dehan", "umur": 17, "kelas": "XII"}
print("Dictionary:", siswa)

# Mengakses nilai
print("Nama:", siswa["nama"])
print("Umur (get):", siswa.get("umur"))
print("Alamat (get, default):", siswa.get("alamat", "Tidak ada"))

# Menambah dan mengubah
siswa["kota"] = "Subang"
siswa["umur"] = 18
print("Setelah diubah:", siswa)

# Menghapus
del siswa["kelas"]
siswa.pop("kota")
print("Setelah dihapus:", siswa)

# Keys, values, items
print("Keys:", list(siswa.keys()))
print("Values:", list(siswa.values()))
print("Items:", list(siswa.items()))

# Perulangan
for kunci, nilai in siswa.items():
    print(kunci, "->", nilai)

# Cek key
print("'nama' ada?", "nama" in siswa)
print("Jumlah pasangan:", len(siswa))

# Nested dictionary
kelas = {
    "siswa1": {"nama": "Dehan", "nilai": 85},
    "siswa2": {"nama": "Budi", "nilai": 90},
}
print("Nilai Budi:", kelas["siswa2"]["nilai"])

for kode, data in kelas.items():
    print(kode, ":", data["nama"], "-", data["nilai"])

# Dictionary comprehension
kuadrat = {n: n ** 2 for n in range(1, 6)}
print("Kuadrat:", kuadrat)