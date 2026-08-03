# ==============================================================================
# LOOPS IN PYTHON (Perulangan / Looping)
# ==============================================================================
# Perulangan digunakan untuk mengulang eksekusi kode beberapa kali.
# Bayangkan seperti mencuci piring: kamu mengulang gerakan yang sama
# untuk setiap piring sampai semua piring bersih.
# Python memiliki: for loop dan while loop.
# ==============================================================================

"""
1. FOR LOOP DENGAN range()
range(n) menghasilkan angka 0 sampai n-1.
"""

print("--- For loop 5x ---")
for i in range(5):
    print(f"Perulangan ke-{i}")

# range(start, stop)  -> start sampai stop-1
print("\n--- range(2, 7) ---")
for angka in range(2, 7):
    print(angka)                     # 2,3,4,5,6

# range(start, stop, step) -> dengan langkah/lompatan
print("\n--- range(0, 11, 2) = bilangan genap ---")
for genap in range(0, 11, 2):
    print(genap)                     # 0,2,4,6,8,10

# Perulangan mundur
print("\n--- Hitung mundur ---")
for detik in range(5, 0, -1):
    print(detik)
print("Go!")


"""
2. FOR LOOP DENGAN LIST / STRING
"""

print("\n--- Loop list ---")
buah = ["apel", "mangga", "jeruk"]
for item in buah:
    print(f"Saya suka {item}")

print("\n--- Loop string (per karakter) ---")
for huruf in "Python":
    print(huruf)


"""
3. BREAK & CONTINUE
- break    : menghentikan perulangan sepenuhnya
- continue : melompati iterasi saat ini, lanjut ke iterasi berikutnya
"""

print("\n--- break: berhenti saat ketemu 5 ---")
for angka in range(1, 11):
    if angka == 5:
        break
    print(angka)                     # 1,2,3,4

print("\n--- continue: lewati angka genap ---")
for angka in range(1, 8):
    if angka % 2 == 0:
        continue
    print(angka)                     # 1,3,5,7


"""
4. NESTED LOOP (Perulangan Bersarang / di dalam perulangan)
"""

print("\n--- Tabel perkalian 3x3 ---")
for baris in range(1, 4):
    for kolom in range(1, 4):
        print(baris * kolom, end=" ")
    print()                          # pindah baris

print("\n--- Bintang segitiga ---")
for i in range(1, 6):
    print("*" * i)


"""
5. WHILE LOOP
Perulangan selama kondisinya masih True.
"""

print("\n--- While: hitung 1 sampai 5 ---")
counter = 1
while counter <= 5:
    print(f"Counter: {counter}")
    counter += 1                     # JANGAN LUPA! mencegah infinite loop


print("\n--- While dengan break ---")
tebakan = 0
while True:
    tebakan = int(input("Tebak angka (1-10): "))
    if tebakan == 7:
        print("Benar! Angka rahasianya adalah 7.")
        break
    print("Salah, coba lagi...")


"""
6. ELSE PADA LOOP
Blok else dijalankan jika loop selesai TANPA break.
"""

print("\n--- For-else ---")
for i in range(3):
    print(i)
else:
    print("Loop selesai tanpa break!")

print("\n--- For-else dengan break ---")
for i in range(1, 6):
    if i == 3:
        print("Ketemu 3, break!")
        break
else:
    print("Tidak ada break, tidak tercetak")


"""
7. CONTOH PROGRAM: Menjumlah & Mencari Faktor
"""

print("\n=== MENJUMLAHKAN 1 SAMPAI N ===")
n = int(input("Masukkan angka N: "))
total = 0
for i in range(1, n + 1):
    total += i
print(f"Jumlah 1 + 2 + ... + {n} = {total}")


print("\n=== MENCARI FAKTOR DARI SEBUAH ANGKA ===")
angka = int(input("Masukkan angka: "))
print(f"Faktor dari {angka} adalah:")
for i in range(1, angka + 1):
    if angka % i == 0:
        print(i, end=" ")
print()


print("\n=== DERET FIBONACCI ===")
jumlah_suku = int(input("Berapa suku Fibonacci? "))
a, b = 0, 1
for _ in range(jumlah_suku):
    print(a, end=" ")
    a, b = b, a + b
print()
