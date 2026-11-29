
# Bab 17: File Handling Python

# Membuat dan menulis file
with open("data.txt", "w") as file:
    file.write("Belajar Python Dasar\n")
    file.write("Bab 17 - File Handling\n")
    file.write("Membaca dan menulis file")

print("File berhasil dibuat!")

# Membaca file
with open("data.txt", "r") as file:
    isi = file.read()

print("\nIsi file:")
print(isi)

# Menambahkan isi file
with open("data.txt", "a") as file:
    file.write("\nBelajar Python semakin menyenangkan!")

print("\nData berhasil ditambahkan!")

# Membaca kembali file
with open("data.txt", "r") as file:
    print("\nIsi terbaru:")
    print(file.read())
