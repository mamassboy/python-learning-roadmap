# ==============================================================================
# LAMBDA FUNCTIONS (Fungsi Anonim / Lambda)
# ==============================================================================
# Lambda adalah fungsi kecil satu baris tanpa nama (anonim).
# Berguna untuk operasi sederhana yang dipakai sekali atau diteruskan
# ke fungsi lain seperti sorted(), map(), filter().
# ==============================================================================

"""
1. SINTAKS DASAR LAMBDA
lambda parameter1, parameter2: ekspresi
"""

# Fungsi biasa
def tambah_biasa(a, b):
    return a + b

# Versi lambda
tambah_lambda = lambda a, b: a + b

print("Fungsi biasa:", tambah_biasa(3, 4))     # 7
print("Lambda:", tambah_lambda(3, 4))          # 7

# Lambda tanpa variabel
print("Lambda langsung:", (lambda x: x * 2)(10))  # 20


"""
2. LAMBDA SATU PARAMETER
"""

kuadrat = lambda x: x ** 2
print("Kuadrat 7:", kuadrat(7))         # 49

kali_tiga = lambda n: n * 3
print("5 x 3:", kali_tiga(5))           # 15


"""
3. LAMBDA DENGAN sorted() - Mengurutkan Berdasarkan Aturan Khusus
"""

# Mengurutkan list tuple berdasarkan elemen kedua (a[1])
mahasiswa = [("Dimas", 20), ("Siti", 19), ("Budi", 22), ("Ana", 18)]
urut_umur = sorted(mahasiswa, key=lambda m: m[1])
print("Diurutkan umur:", urut_umur)

# Mengurutkan dict berdasarkan nilai
nilai_murid = {"Dimas": 90, "Siti": 75, "Budi": 88}
urut_nilai = sorted(nilai_murid.items(), key=lambda item: item[1], reverse=True)
print("Urut nilai terbesar:", urut_nilai)


"""
4. LAMBDA DENGAN map() - Menerapkan Fungsi ke Semua Elemen
"""

# map(fungsi, iterable) -> object map, ubah ke list
angka = [1, 2, 3, 4, 5]

kuadrat_map = list(map(lambda x: x ** 2, angka))
print("Kuadrat:", kuadrat_map)          # [1, 4, 9, 16, 25]
kubik_map = list(map(lambda x: x ** 3, angka))
print("Kubik:", kubik_map)              # [1, 8, 27, 64, 125]

nama = ["dimas", "siti", "budi"]
kapital = list(map(lambda n: n.title(), nama))
print("Nama kapital:", kapital)         # ['Dimas', 'Siti', 'Budi']


"""
5. LAMBDA DENGAN filter() - Menyaring Elemen Berdasarkan Kondisi
"""

# filter(fungsi_kondisi, iterable) -> hanya True yang diambil
genap = list(filter(lambda x: x % 2 == 0, range(1, 11)))
print("Genap:", genap)                  # [2, 4, 6, 8, 10]

kata_4 = list(filter(lambda k: len(k) >= 4, ["apel", "duren", "nanas"]))
print("Kata >= 4 huruf:", kata_4)


"""
6. LAMBDA DENGAN reduce() - Mengakumulasi Nilai
(from functools import reduce)
"""

from functools import reduce

# reduce(mengakumulasi dua argumen, iterable)
total = reduce(lambda a, b: a + b, [1, 2, 3, 4, 5])
print("Total:", total)                 # 15

maks = reduce(lambda a, b: a if a > b else b, [12, 45, 7, 90, 33])
print("Nilai maksimum:", maks)         # 90


"""
7. KAPAN MEMAKAI LAMBDA vs def?
- Gunakan def jika fungsi: kompleks, banyak baris, atau dipakai ulang.
- Gunakan lambda jika fungsi: sangat sederhana dan sekali pakai.
"""

# Yang BAIK (lambda dalam map)
usia = [5, 12, 18, 60]
dewasa = list(map(lambda u: "Dewasa" if u >= 17 else "Anak", usia))
print("Status:", dewasa)

# Yang KURANG cocok untuk lambda (terlalu kompleks)
def klasifikasi_usia(u):
    if u < 0:
        return "Tidak valid"
    elif u <= 5:
        return "Balita"
    elif u <= 17:
        return "Remaja"
    elif u <= 60:
        return "Dewasa"
    return "Lansia"

for u in [3, 15, 30, 70]:
    print(f"Usia {u}: {klasifikasi_usia(u)}")


"""
8. CONTOH PROGRAM: Pemesanan Menu Restoran
"""

print("\n=== PROGRAM DISKON RESTORAN ===")
menu = [
    {"nama": "Nasi Goreng", "harga": 25000},
    {"nama": "Mie Ayam", "harga": 20000},
    {"nama": "Sate Ayam", "harga": 30000},
    {"nama": "Es Teh", "harga": 5000},
]

# Menu diurutkan dari termurah
menus = sorted(menu, key=lambda m: m["harga"])
for m in menus:
    print(f"{m['nama']}: Rp{m['harga']:,}")

# Filter makanan di atas 15000
mahal = list(filter(lambda m: m["harga"] > 15000, menu))
print("\nMenu di atas Rp15.000:")
for m in mahal:
    print(f"- {m['nama']}")

# Terapkan pajak 10% ke semua harga
with_tax = list(map(lambda m: {**m, "harga_tax": int(m["harga"] * 1.1)}, menu))
print("\nHarga setelah pajak 10%:")
for m in with_tax:
    print(f"{m['nama']}: Rp{m['harga_tax']:,}")

# Total belanja menggunakan reduce
total_belanja = reduce(lambda total, m: total + m["harga"], menu, 0)
print(f"\nTotal seluruh menu: Rp{total_belanja:,}")


# TUGAS LATIHAN:
# 1. Buat [list(map(lambda...))] untuk mengubah daftar suhu Celcius ke Fahrenheit.
# 2. Gunakan filter untuk ambil bilangan < 50 dari [10, 45, 60, 23, 89, 30].
# 3. Gunakan sorted dengan lambda untuk urutkan data berdasarkan 'harga'.
