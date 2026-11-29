# if, elif, else
nilai = 85

if nilai >= 90:
    print("Grade A+")
elif nilai >= 80:
    print("Grade A")
elif nilai >= 70:
    print("Grade B")
else:
    print("Perlu belajar lagi")

# for dengan range
for i in range(1, 6):
    print("Perulangan for ke-", i)

# for pada list
buah = ["apel", "jeruk", "mangga"]
for b in buah:
    print("Buah:", b)

# while
n = 3
while n > 0:
    print("Hitung mundur:", n)
    n -= 1

# break: menghentikan perulangan
for i in range(1, 10):
    if i == 4:
        print("Berhenti di", i)
        break
    print("i =", i)

# continue: melewati satu iterasi
for i in range(1, 6):
    if i == 3:
        continue
    print("Tanpa angka 3:", i)

# pass: blok kosong
for i in range(2):
    pass
print("Selesai")