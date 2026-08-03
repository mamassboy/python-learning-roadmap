# ==============================================================================
# OPERATORS IN PYTHON (Operator di Python)
# ==============================================================================
# Operator adalah simbol khusus yang digunakan untuk melakukan operasi
# pada nilai (operand). Contohnya: penjumlahan (+), pengurangan (-), dll.
# An operator is a special symbol used to perform operations on values (operands).
# ==============================================================================

"""
1. ARITHMETIC OPERATORS (Operator Aritmatika)
Digunakan untuk perhitungan matematika dasar.
"""

# Penjumlahan (+)
a = 10
b = 3
print("Penjumlahan:", a + b)          # 13

# Pengurangan (-)
print("Pengurangan:", a - b)          # 7

# Perkalian (*)
print("Perkalian:", a * b)            # 30

# Pembagian (/) - hasil selalu FLOAT
print("Pembagian:", a / b)            # 3.3333333333333335

# Pembagian Bulat (//) - hasil dibulatkan ke bawah
print("Pembagian Bulat:", a // b)     # 3

# Sisa Bagi / Modulus (%)
print("Sisa Bagi:", a % b)            # 1

# Pangkat (**)
print("Pangkat:", a ** b)             # 1000

print()

# Contoh penerapan dunia nyata: Menghitung total belanja dan kembalian
harga_barang = 15000
jumlah_item = 3
total_belanja = harga_barang * jumlah_item
uang_dibayar = 50000
kembalian = uang_dibayar - total_belanja

print("--- Contoh Belanja ---")
print("Total Belanja :", total_belanja)
print("Kembalian     :", kembalian)


"""
2. COMPARISON OPERATORS (Operator Perbandingan)
Digunakan untuk membandingkan dua nilai. Hasilnya SELALU Boolean (True/False).
"""

x = 5
y = 8

print("\n--- Operator Perbandingan ---")
print("x == y (sama dengan):", x == y)        # False
print("x != y (tidak sama) :", x != y)        # True
print("x > y  (lebih besar):", x > y)         # False
print("x < y  (lebih kecil):", x < y)         # True
print("x >= 5 (lebih/sama) :", x >= 5)        # True
print("x <= 5 (kurang/sama):", x <= 5)        # True

# Contoh dunia nyata: Cek apakah pengguna sudah cukup umur
usia = 17
batas_usia = 17
print("\nBoleh menonton film 17+?", usia >= batas_usia)  # True


"""
3. LOGICAL OPERATORS (Operator Logika)
Digunakan untuk menggabungkan beberapa kondisi. Hasilnya Boolean.
- and : True jika SEMUA kondisi True
- or  : True jika SALAH SATU kondisi True
- not : Membalikkan nilai (True jadi False, dan sebaliknya)
"""

sudah_login = True
punya_akses = False
umur = 20

print("\n--- Operator Logika ---")
print("and:", sudah_login and punya_akses)   # False
print("or :", sudah_login or punya_akses)    # True
print("not:", not sudah_login)               # False

# Contoh dunia nyata: Verifikasi pendaftaran aplikasi
setuju_syarat = True
usia_cukup = umur >= 17
print("Boleh mendaftar?", setuju_syarat and usia_cukup)  # True


"""
4. ASSIGNMENT OPERATORS (Operator Penugasan)
Digunakan untuk menetapkan nilai ke variabel dengan lebih ringkas.
"""

print("\n--- Operator Penugasan ---")
score = 10
score += 5    # sama dengan score = score + 5  => 15
print("score += 5  ->", score)

score -= 3    # sama dengan score = score - 3  => 12
print("score -= 3  ->", score)

score *= 2    # sama dengan score = score * 2  => 24
print("score *= 2  ->", score)

score /= 4    # sama dengan score = score / 4  => 6.0
print("score /= 4  ->", score)

score //= 2   # sama dengan score = score // 2 => 3.0
print("score //= 2 ->", score)

score %= 2    # sama dengan score = score % 2  => 1.0
print("score %= 2  ->", score)


"""
5. MEMBERSHIP OPERATORS (Operator Keanggotaan)
Digunakan untuk mengecek apakah suatu nilai ADA di dalam sebuah koleksi
(list, string, tuple, dll). Hasilnya Boolean.
- in    : True jika ada
- not in : True jika tidak ada
"""

print("\n--- Operator Keanggotaan ---")
nama = "Dimas"
print("'D' in nama   :", "D" in nama)          # True
print("'z' in nama   :", "z" in nama)          # False
print("'z' not in nama:", "z" not in nama)      # True

buah = ["apel", "mangga", "jeruk"]
print("'apel' in buah:", "apel" in buah)        # True
print("'durian' in buah:", "durian" in buah)    # False


"""
6. IDENTITY OPERATORS (Operator Identitas)
Digunakan untuk membandingkan apakah dua variabel merujuk ke objek yang SAMA.
- is    : True jika objek yang sama
- is not: True jika objek berbeda
"""

print("\n--- Operator Identitas ---")
list_a = [1, 2, 3]
list_b = [1, 2, 3]
list_c = list_a

print("list_a is list_c:", list_a is list_c)      # True (sama persis objek)
print("list_a is list_b:", list_a is list_b)      # False (konten sama, tapi objek berbeda)
print("list_a == list_b:", list_a == list_b)      # True (nilai/isi sama)

