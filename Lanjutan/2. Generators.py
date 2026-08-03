# ==============================================================================
# GENERATORS IN PYTHON (Generator)
# ==============================================================================
# Generator adalah fungsi khusus yang menghasilkan nilai SATU PER SATU
# (secara lazy), bukan sekaligus. Ini sangat hemat memori untuk data besar.
#
# Dibuat dengan kata kunci 'yield' (bukan 'return').
# Bayangkan seperti antrean: kamu mengambil satu per satu, bukan semua sekaligus.
# ==============================================================================


"""
1. PERBANDINGAN return vs yield
- return : mengembalikan nilai, lalu fungsi BERHENTI.
- yield  : mengembalikan nilai, fungsi 'PAUS' dan bisa dilanjutkan lagi.
"""

print("--- return vs yield ---")

def counter_return(n):
    return list(range(n))       # membangun semua sekaligus

def counter_yield(n):
    for i in range(n):
        yield i                 # menghasilkan satu per satu

# return: mengembalikan list lengkap
print("return:", counter_return(5))

# yield: mengembalikan generator object
gen = counter_yield(5)
print("yield:", gen)            # <generator object ...>
print("Nilai:", list(gen))      # [0, 1, 2, 3, 4]


"""
2. MENGONSUMSI GENERATOR
Generator bisa di-iterasi dengan for, atau diambil dengan next().
"""

print("\n--- Mengkonsumsi Generator ---")

def hitung():
    yield 1
    yield 2
    yield 3

g = hitung()
print(next(g))    # 1
print(next(g))    # 2
print(next(g))    # 3
# print(next(g))  # StopIteration (sudah habis)


"""
3. GENERATOR vs LIST - HEMAT MEMORI
Generator tidak menyimpan semua nilai di memori.
"""

print("\n--- Perbandingan Memori ---")

# List: semua angka disimpan di memori
import sys
list_besar = list(range(1_000_000))
print("Ukuran list:", sys.getsizeof(list_besar), "bytes")

# Generator: tidak menyimpan apa pun, hanya tahu cara menghasilkan
def gen_besar():
    for i in range(1_000_000):
        yield i

g_besar = gen_besar()
print("Ukuran generator:", sys.getsizeof(g_besar), "bytes")


"""
4. GENERATOR EXPRESSION
Versi ringkas generator (mirip list comprehension, tapi pakai kurung bulat).
"""

print("\n--- Generator Expression ---")

# List comprehension (menyimpan semua)
kuadrat_list = [x ** 2 for x in range(10)]
# Generator expression (menghasilkan per satu)
kuadrat_gen = (x ** 2 for x in range(10))

print("List type:", type(kuadrat_list))
print("Gen type:", type(kuadrat_gen))
print("Nilai gen:", list(kuadrat_gen))


"""
5. GENERATOR DENGAN KONDISI DAN LOOP
"""

print("\n--- Generator dengan logika ---")

# Menghasilkan bilangan genap tak hingga (dengan batas manual)
def gen_genap(maks):
    angka = 0
    while angka <= maks:
        yield angka
        angka += 2

for genap in gen_genap(10):
    print(genap, end=" ")       # 0 2 4 6 8 10
print()


"""
6. INFINITE GENERATOR (Hati-hati!)
Generator bisa menghasilkan nilai tak terbatas. Gunakan dengan break.
"""

print("\n--- Infinite Generator ---")

def fibonacci_infinite():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

fib = fibonacci_infinite()
print("10 bilangan Fibonacci pertama:", end=" ")
for _ in range(10):
    print(next(fib), end=" ")
print()


"""
7. MENGGABUNGKAN GENERATOR DENGAN FUNGSI BANGUNAN
"""

print("\n--- Generator + sum/max ---")

# Menghitung jumlah tanpa membuat list besar
total = sum(i for i in range(1_000_001))
print("Jumlah 1..1.000.000:", total)

# Mencari nilai maksimum
maks = max(x for x in range(0, 100, 7))
print("Maks kelipatan 7 di bawah 100:", maks)


"""
8. CONTOH PROGRAM: Membaca File BESAR Baris Per Baris
Ini kasus paling umum penggunaan generator.
"""

print("\n=== MEMBACA FILE BESAR (Simulasi) ===")

# Simulasi file dengan banyak baris
def buat_file_log(nama, jumlah_baris):
    with open(nama, "w", encoding="utf-8") as f:
        for i in range(1, jumlah_baris + 1):
            f.write(f"Baris ke-{i}: data login {i}\n")

buat_file_log("data_output/log.txt", 1000)

# Generator membaca file baris per baris (hemat memori)
def baca_baris(nama_file):
    with open(nama_file, "r", encoding="utf-8") as f:
        for baris in f:
            yield baris.strip()

# Hanya proses 5 baris pertama
pembaca = baca_baris("data_output/log.txt")
for _ in range(5):
    print(next(pembaca))

# Menghitung total baris dengan generator (tanpa memuat semua)
total_baris = sum(1 for _ in baca_baris("data_output/log.txt"))
print(f"Total baris: {total_baris}")


# TUGAS LATIHAN:
# 1. Buat generator yang menghasilkan kuadrat bilangan dari 1 sampai n.
# 2. Buat generator 'gen_pangkat' yang menghasilkan 2**0, 2**1, 2**2, dst.
# 3. Bandingkan sys.getsizeof() list vs generator untuk 100000 elemen.
