# ==============================================================================
# LATIHAN SOAL TINGKAT DASAR (Exercises - Beginner Level)
# ==============================================================================
# Kerjakan latihan ini secara berurutan untuk menguji pemahamanmu.
# Setiap soal punya petunjuk dan jawaban di bagian bawah.
# JANGAN melihat jawaban sebelum mencoba sendiri! 
# ==============================================================================

print("""
============================================================
 LATIHAN 1: SAPAAN SEDERHANA
============================================================
Buat variabel 'nama' berisi namamu, lalu cetak:
"Halo, saya [nama]. Senang belajar Python!"
""")
# Tulis jawabanmu di sini:
# nama = "Kamu"
# print(f"Halo, saya {nama}. Senang belajar Python!")


print("""
============================================================
 LATIHAN 2: KONVERSI SUHU
============================================================
Buat program yang menerima suhu dalam Celcius (float),
lalu mengubahnya ke Fahrenheit: F = (C * 9/5) + 32
""")
# Tulis jawabanmu di sini:
# c = float(input("Suhu Celcius: "))
# f = (c * 9/5) + 32
# print(f"{c}°C = {f:.1f}°F")


print("""
============================================================
 LATIHAN 3: GENAP ATAU GANJIL
============================================================
Buat program yang menerima angka, lalu menentukan
apakah angka tersebut genap atau ganjil.
""")
# Tulis jawabanmu di sini:
# angka = int(input("Masukkan angka: "))
# if angka % 2 == 0:
#     print(f"{angka} adalah bilangan GENAP")
# else:
#     print(f"{angka} adalah bilangan GANJIL")


print("""
============================================================
 LATIHAN 4: FAKTORIAL
============================================================
Buat program yang menerima angka n, lalu menghitung
faktorial n! = n * (n-1) * (n-2) * ... * 1
Contoh: 5! = 5*4*3*2*1 = 120
""")
# Tulis jawabanmu di sini:
# n = int(input("Masukkan angka: "))
# faktorial = 1
# for i in range(1, n + 1):
#     faktorial *= i
# print(f"{n}! = {faktorial}")


print("""
============================================================
 LATIHAN 5: NILAI RATA-RATA
============================================================
Buat program yang menerima 3 nilai mata pelajaran,
lalu menghitung rata-rata dan menentukan predikat:
A (>=90), B (>=80), C (>=70), D (>=60), E (<60)
""")
# Tulis jawabanmu di sini:
# mtk = float(input("Nilai Matematika: "))
# ipa = float(input("Nilai IPA: "))
# bing = float(input("Nilai B. Inggris: "))
# rata = (mtk + ipa + bing) / 3
# if rata >= 90: predikat = "A"
# elif rata >= 80: predikat = "B"
# elif rata >= 70: predikat = "C"
# elif rata >= 60: predikat = "D"
# else: predikat = "E"
# print(f"Rata-rata: {rata:.2f}, Predikat: {predikat}")


print("""
============================================================
 LATIHAN 6: DAFTAR NILAI SISWA
============================================================
Buat list berisi 5 nilai. Hitung:
1. Nilai tertinggi (max)
2. Nilai terendah (min)
3. Rata-rata
4. Berapa siswa yang lulus (>= 75)
""")
# Tulis jawabanmu di sini:
# nilai = [80, 65, 90, 75, 55]
# lulus = [n for n in nilai if n >= 75]
# print(f"Tertinggi: {max(nilai)}")
# print(f"Terendah: {min(nilai)}")
# print(f"Rata-rata: {sum(nilai)/len(nilai):.2f}")
# print(f"Jumlah lulus: {len(lulus)}")


print("""
============================================================
 LATIHAN 7: KALKULATOR DENGAN FUNGSI
============================================================
Buat fungsi 'kalkulator(a, b, operasi)' yang mendukung
+, -, *, /, dan %. Kembalikan hasilnya.
""")
# Tulis jawabanmu di sini:
# def kalkulator(a, b, operasi):
#     if operasi == "+": return a + b
#     elif operasi == "-": return a - b
#     elif operasi == "*": return a * b
#     elif operasi == "/": return a / b if b != 0 else "Error"
#     elif operasi == "%": return a % b
#     else: return "Operasi tidak dikenal"
#
# print(kalkulator(10, 3, "+"))   # 13
# print(kalkulator(10, 3, "%"))   # 1


print("""
============================================================
 LATIHAN 8: KAMUS SEDERHANA
============================================================
Buat dict berisi 5 kata Indonesia -> Inggris.
Lalu buat program yang mencari terjemahan berdasarkan input.
""")
# Tulis jawabanmu di sini:
# kamus = {"apel": "apple", "mangga": "mango", "nasi": "rice",
#          "air": "water", "buku": "book"}
# kata = input("Cari kata: ").lower()
# if kata in kamus:
#     print(f"{kata} = {kamus[kata]}")
# else:
#     print("Kata tidak ditemukan di kamus.")


print("""
============================================================
 LATIHAN 9: POLA BINTANG
============================================================
Buat segitiga bintang dengan tinggi yang ditentukan user:
*
**
***
****
*****
""")
# Tulis jawabanmu di sini:
# tinggi = int(input("Tinggi segitiga: "))
# for i in range(1, tinggi + 1):
#     print("*" * i)


print("""
============================================================
 LATIHAN 10: PIRAMIDA TERBALIK
============================================================
Buat program menebak angka acak 1-10. Beri kesempatan
3 kali. Beri petunjuk "Terlalu besar" / "Terlalu kecil".
""")
# Tulis jawabanmu di sini:
# import random
# angka_rahasia = random.randint(1, 10)
# for kesempatan in range(3):
#     tebak = int(input(f"Tebakan ({kesempatan+1}/3): "))
#     if tebak == angka_rahasia:
#         print("Selamat, benar!")
#         break
#     elif tebak > angka_rahasia:
#         print("Terlalu besar!")
#     else:
#         print("Terlalu kecil!")
# else:
#     print(f"Kesempatan habis. Angkanya: {angka_rahasia}")


print("""
============================================================
SELESAI! Bagus!
 Jika sudah menguasai semua soal di atas, kamu siap
 lanjut ke TINGKAT MENENGAH.
============================================================
""")


# ==============================================================================
# JAWABAN LENGKAP (Buka saat sudah mencoba sendiri)
# ==============================================================================
"""
JAWABAN 1:
nama = "Dimas"
print(f"Halo, saya {nama}. Senang belajar Python!")

JAWABAN 2:
c = float(input("Suhu Celcius: "))
f = (c * 9/5) + 32
print(f"{c} C = {f:.1f} F")

JAWABAN 3:
angka = int(input("Masukkan angka: "))
if angka % 2 == 0:
    print(f"{angka} adalah bilangan GENAP")
else:
    print(f"{angka} adalah bilangan GANJIL")

JAWABAN 4:
n = int(input("Masukkan angka: "))
faktorial = 1
for i in range(1, n + 1):
    faktorial *= i
print(f"{n}! = {faktorial}")

JAWABAN 5:
mtk = float(input("Nilai Matematika: "))
ipa = float(input("Nilai IPA: "))
bing = float(input("Nilai B. Inggris: "))
rata = (mtk + ipa + bing) / 3
if rata >= 90: predikat = "A"
elif rata >= 80: predikat = "B"
elif rata >= 70: predikat = "C"
elif rata >= 60: predikat = "D"
else: predikat = "E"
print(f"Rata-rata: {rata:.2f}, Predikat: {predikat}")

JAWABAN 6:
nilai = [80, 65, 90, 75, 55]
lulus = [n for n in nilai if n >= 75]
print(f"Tertinggi: {max(nilai)}")
print(f"Terendah: {min(nilai)}")
print(f"Rata-rata: {sum(nilai)/len(nilai):.2f}")
print(f"Jumlah lulus: {len(lulus)}")

JAWABAN 7:
def kalkulator(a, b, operasi):
    if operasi == "+": return a + b
    elif operasi == "-": return a - b
    elif operasi == "*": return a * b
    elif operasi == "/": return a / b if b != 0 else "Error"
    elif operasi == "%": return a % b
    else: return "Operasi tidak dikenal"
print(kalkulator(10, 3, "+"))
print(kalkulator(10, 3, "%"))

JAWABAN 8:
kamus = {"apel": "apple", "mangga": "mango", "nasi": "rice",
         "air": "water", "buku": "book"}
kata = input("Cari kata: ").lower()
if kata in kamus:
    print(f"{kata} = {kamus[kata]}")
else:
    print("Kata tidak ditemukan di kamus.")

JAWABAN 9:
tinggi = int(input("Tinggi segitiga: "))
for i in range(1, tinggi + 1):
    print("*" * i)

JAWABAN 10:
import random
angka_rahasia = random.randint(1, 10)
for kesempatan in range(3):
    tebak = int(input(f"Tebakan ({kesempatan+1}/3): "))
    if tebak == angka_rahasia:
        print("Selamat, benar!")
        break
    elif tebak > angka_rahasia:
        print("Terlalu besar!")
    else:
        print("Terlalu kecil!")
else:
    print(f"Kesempatan habis. Angkanya: {angka_rahasia}")
"""
