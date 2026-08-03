# ==============================================================================
# TYPE CONVERSION IN PYTHON (Konversi Tipe Data / Casting)
# ==============================================================================
# Casting adalah proses mengubah satu tipe data menjadi tipe data lain.
# Contoh: "123" (string) -> 123 (integer)
# ==============================================================================

"""
1. MENGAKSES PANJANG / INFO SINGKAT

Castring dilakukan dengan fungsi bawaan:
- int(x)  : mengubah ke integer (bilangan bulat)
- float(x): mengubah ke float (bilangan desimal)
- str(x)  : mengubah ke string (teks)
- bool(x) : mengubah ke boolean (True/False)
- list(x) : mengubah ke list
- tuple(x): mengubah ke tuple
- set(x)  : mengubah ke set
"""


"""
2. STRING -> NUMBER (Teks menjadi Angka)
"""

nilai_str = "25"
usia_str = "20.5"

nilai_int = int(nilai_str)        # "25" -> 25
usia_float = float(usia_str)      # "20.5" -> 20.5

print(nilai_int, type(nilai_int))        # 25 <class 'int'>
print(usia_float, type(usia_float))      # 20.5 <class 'float'>

# PERHATIAN: string yang berisi teks TIDAK BISA diubah ke angka
# int("abc") -> ERROR!
# int("25.5") -> ERROR! (karena ada titik)

# Contoh dari input() - hasil input selalu string
umur = int(input("Masukkan umur kamu: "))
print("Tahun depan umurmu:", umur + 1)


"""
3. NUMBER -> STRING (Angka menjadi Teks)
"""

umur_int = 21
umur_str = str(umur_int)
print(umur_str, type(umur_str))        # "21" <class 'str'>

pi = 3.14
print("Nilai pi adalah " + str(pi))    # perlu diubah agar bisa digabung dengan +


"""
4. INT <-> FLOAT (Bilangan Bulat dan Desimal)
"""

# int -> float : selalu berhasil, ditambahkan .0
angka_int = 10
angka_float = float(angka_int)
print(angka_float)                     # 10.0

# float -> int : angka desimal DIBUANG (tidak dibulatkan!)
angka_desimal = 9.99
angka_bulat = int(angka_desimal)
print(angka_bulat)                     # 9  (bukan 10!)


"""
5. KONVERSI KE BOOLEAN
"""

# Aturan umum: 0, "", None, [], (), {} -> False
# Semua nilai lain -> True
print(bool(1))          # True
print(bool(0))          # False
print(bool(-5))         # True
print(bool(""))         # False  (string kosong)
print(bool("Hello"))    # True
print(bool([]))         # False  (list kosong)
print(bool(None))       # False


"""
6. KONVERSI KOLEKSI (list, tuple, set)
"""

# list -> tuple
data_list = [1, 2, 3, 2, 1]
data_tuple = tuple(data_list)
print(data_tuple, type(data_tuple))    # (1, 2, 3, 2, 1)

# tuple -> list
data_t = (5, 6, 7)
data_l = list(data_t)
print(data_l, type(data_l))            # [5, 6, 7]

# list -> set (otomatis menghilangkan duplikat!)
data_l2 = [1, 2, 3, 2, 1, 4]
data_aset = set(data_l2)
print(data_aset, type(data_aset))      # {1, 2, 3, 4}

# string -> list (dipecah per karakter)
kata = "Python"
print(list(kata))                      # ['P', 'y', 't', 'h', 'o', 'n']


"""
7. CONTOH PROGRAM: Menghitung Rata-rata dengan Konversi
"""

print("\n=== PROGRAM RATA-RATA ===")
nilai1 = float(input("Masukkan nilai 1: "))
nilai2 = float(input("Masukkan nilai 2: "))
nilai3 = float(input("Masukkan nilai 3: "))

rata_rata = (nilai1 + nilai2 + nilai3) / 3
print(f"Rata-rata: {rata_rata:.2f}")
print(f"Tipe data hasil: {type(rata_rata)}")

# Mengonversi ke integer jika ingin angka bulat
bulat_bawah = int(rata_rata)
print(f"Rata-rata dibulatkan ke bawah: {bulat_bawah}")

# Menggunakan round() untuk pembulatan sebenarnya
print(f"Rata-rata dibulatkan: {round(rata_rata)}")


"""
8. LATIHAN SINGKAT: Apa Hasilnya?
"""

# 1. int("7") + 3
print(int("7") + 3)                    # 10

# 2. str(100) * 2
print(str(100) * 2)                    # "100100" (bukan 200!)

# 3. int(9.7)
print(int(9.7))                        # 9

# 4. float("3") + 0.5
print(float("3") + 0.5)                # 3.5

# 5. bool("False")
print(bool("False"))                   # True (karena string tidak kosong!)

