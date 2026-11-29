
# Bab 16: Exception Handling Python

def pembagian(a, b):
    try:
        hasil = a / b

    except ZeroDivisionError:
        print("Error: Tidak bisa membagi dengan nol!")

    except TypeError:
        print("Error: Input harus berupa angka!")

    else:
        print("Hasil pembagian:", hasil)

    finally:
        print("Program selesai dijalankan.")


# Contoh penggunaan
pembagian(10, 2)

print()

pembagian(10, 0)

print()

pembagian(10, "dua")
