# ==============================================================================
# LATIHAN SOAL TINGKAT MENENGAH (Exercises - Intermediate Level)
# ==============================================================================
# Kerjakan latihan ini secara berurutan. Setiap soal punya petunjuk
# dan jawaban lengkap di bagian bawah. Coba dulu sendiri!
# ==============================================================================

print("""
============================================================
 LATIHAN 1: COMPREHENSION
============================================================
Dengan list comprehension, buat list berisi kuadrat dari
semua bilangan genap antara 1 sampai 20.
""")
# Jawaban:
# [x**2 for x in range(1,21) if x % 2 == 0]


print("""
============================================================
 LATIHAN 2: LAMBDA
============================================================
Gunakan lambda + map untuk mengubah list suhu dalam Celcius
ke Fahrenheit: [(9/5)*c + 32]. Test dengan [0, 25, 100, -5].
""")
# Jawaban:
# celcius = [0, 25, 100, -5]
# fahrenheit = list(map(lambda c: (9/5)*c + 32, celcius))
# print(fahrenheit)  # [32.0, 77.0, 212.0, 23.0]


print("""
============================================================
 LATIHAN 3: ERROR HANDLING
============================================================
Buat fungsi 'konversi_int(teks)' yang mengembalikan int,
dan menangkap ValueError jika teks bukan angka.
""")
# Jawaban:
# def konversi_int(teks):
#     try:
#         return int(teks)
#     except ValueError:
#         return None
# print(konversi_int("123"))   # 123
# print(konversi_int("abc"))   # None


print("""
============================================================
 LATIHAN 4: MODUL
============================================================
Buat modul 'hitung_luas.py' berisi fungsi luas_persegi(sisi)
dan luas_segitiga(alas, tinggi). Import dan gunakan keduanya.
""")
# Jawaban (buat file hitung_luas.py):
# def luas_persegi(sisi):
#     return sisi ** 2
# def luas_segitiga(alas, tinggi):
#     return 0.5 * alas * tinggi
# # Di file lain:
# import hitung_luas
# print(hitung_luas.luas_persegi(4))


print("""
============================================================
 LATIHAN 5: FILE HANDLING
============================================================
Buat program yang menulis 10 angka pertama (1-10) ke file
'angka.txt', lalu membaca dan menjumlahkannya.
""")
# Jawaban:
# with open("angka.txt", "w") as f:
#     for i in range(1, 11):
#         f.write(f"{i}\n")
# total = 0
# with open("angka.txt", "r") as f:
#     for baris in f:
#         total += int(baris.strip())
# print(total)  # 55


print("""
============================================================
 LATIHAN 6: OOP
============================================================
Buat class 'Pesawat' dengan atribut nama & kapasitas.
Buat method 'info()' dan method 'terbang()'.
Buat 2 objek dan panggil kedua method.
""")
# Jawaban:
# class Pesawat:
#     def __init__(self, nama, kapasitas):
#         self.nama = nama
#         self.kapasitas = kapasitas
#     def info(self):
#         print(f"{self.nama} - kapasitas {self.kapasitas} penumpang")
#     def terbang(self):
#         print(f"{self.nama} terbang!")
# p1 = Pesawat("Garuda", 200)
# p1.info()
# p1.terbang()


print("""
============================================================
 LATIHAN 7: INHERITANCE
============================================================
Buat class 'Kendaraan' (roda, kecepatan max) dan
class 'SepedaMotor' yang mewarisinya dengan atribut extra 'jenis'.
Coba bawa method info() dari induk.
""")
# Jawaban:
# class Kendaraan:
#     def __init__(self, roda, kecepatan_max):
#         self.roda = roda
#         self.kecepatan_max = kecepatan_max
#     def info(self):
#         print(f"Roda: {self.roda}, Maks: {self.kecepatan_max} km/jam")
# class SepedaMotor(Kendaraan):
#     def __init__(self, jenis):
#         super().__init__(2, 120)
#         self.jenis = jenis
#     def info(self):
#         super().info()
#         print(f"Jenis: {self.jenis}")
# sm = SepedaMotor("Matic")
# sm.info()


print("""
============================================================
SELESAI! Bagus!
 Jika sudah menguasai soal di atas, kamu siap lanjut
 ke TINGKAT LANJUTAN.
============================================================
""")


# ==============================================================================
# JAWABAN LENGKAP
# ==============================================================================
"""
JAWABAN 1:
[x**2 for x in range(1,21) if x % 2 == 0]
# [4, 16, 36, 64, 100, 144, 196, 256, 324, 400]

JAWABAN 2:
celcius = [0, 25, 100, -5]
fahrenheit = list(map(lambda c: (9/5)*c + 32, celcius))
print(fahrenheit)  # [32.0, 77.0, 212.0, 23.0]

JAWABAN 3:
def konversi_int(teks):
    try:
        return int(teks)
    except ValueError:
        return None
print(konversi_int("123"))   # 123
print(konversi_int("abc"))   # None

JAWABAN 4:
# file hitung_luas.py
def luas_persegi(sisi):
    return sisi ** 2
def luas_segitiga(alas, tinggi):
    return 0.5 * alas * tinggi
# Di file lain:
import hitung_luas
print(hitung_luas.luas_persegi(4))   # 16
print(hitung_luas.luas_segitiga(6, 4))  # 12.0

JAWABAN 5:
with open("angka.txt", "w") as f:
    for i in range(1, 11):
        f.write(f"{i}\n")
total = 0
with open("angka.txt", "r") as f:
    for baris in f:
        total += int(baris.strip())
print(total)  # 55

JAWABAN 6:
class Pesawat:
    def __init__(self, nama, kapasitas):
        self.nama = nama
        self.kapasitas = kapasitas
    def info(self):
        print(f"{self.nama} - kapasitas {self.kapasitas} penumpang")
    def terbang(self):
        print(f"{self.nama} terbang!")
p1 = Pesawat("Garuda", 200)
p1.info()
p1.terbang()

JAWABAN 7:
class Kendaraan:
    def __init__(self, roda, kecepatan_max):
        self.roda = roda
        self.kecepatan_max = kecepatan_max
    def info(self):
        print(f"Roda: {self.roda}, Maks: {self.kecepatan_max} km/jam")
class SepedaMotor(Kendaraan):
    def __init__(self, jenis):
        super().__init__(2, 120)
        self.jenis = jenis
    def info(self):
        super().info()
        print(f"Jenis: {self.jenis}")
sm = SepedaMotor("Matic")
sm.info()
"""
