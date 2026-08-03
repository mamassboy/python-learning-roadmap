# ==============================================================================
# ITERATORS IN PYTHON (Iterator)
# ==============================================================================
# Iterator adalah objek yang bisa diiterasi (diambil satu per satu).
# Semua koleksi di Python (list, tuple, set, dict, string) adalah ITERABLE.
# Iterator adalah objek yang MELACAK posisi saat ini dan bisa menghasilkan
# nilai berikutnya.
# ==============================================================================


"""
1. ITERABLE vs ITERATOR
- Iterable  : objek yang bisa di-loop (punya __iter__()). Contoh: list, str.
- Iterator  : objek yang menghasilkan nilai berurutan (punya __next__()).
"""

data = [10, 20, 30]

# data adalah iterable
print("Apakah list iterable?", hasattr(data, "__iter__"))     # True

# iter() mengubah iterable menjadi iterator
it = iter(data)
print("Apakah iterator?", hasattr(it, "__next__"))            # True

# next() mengambil nilai satu per satu
print(next(it))     # 10
print(next(it))     # 20
print(next(it))     # 30
# print(next(it))   # StopIteration (habis!)


"""
2. CARA KERJA LOOP FOR DI BALIK LAYAR
for item in data:  sebenarnya melakukan ini:
1. iter(data) -> dapat iterator
2. next(iterator) berulang kali
3. Tangkap StopIteration untuk berhenti
"""

print("\n--- Simulasi manual for loop ---")

def simulasi_for(iterable):
    iterator = iter(iterable)
    while True:
        try:
            item = next(iterator)
            print(f"Item: {item}")
        except StopIteration:
            break

simulasi_for(["apel", "mangga", "jeruk"])


"""
3. MEMBUAT ITERATOR SENDIRI DENGAN CLASS
Implementasi __iter__() dan __next__().
"""

print("\n--- Membuat Iterator Sendiri ---")

class HitungMundur:
    def __init__(self, mulai):
        self.nilai = mulai

    def __iter__(self):
        # Mengembalikan diri sendiri sebagai iterator
        return self

    def __next__(self):
        if self.nilai <= 0:
            raise StopIteration
        nilai = self.nilai
        self.nilai -= 1
        return nilai

hitung = HitungMundur(5)
for angka in hitung:
    print(angka, end=" ")
print()


"""
4. ITERATOR PADA DICT, STRING, FILE
"""

print("\n--- Iterator pada berbagai tipe ---")

# String
for huruf in iter("Python"):
    print(huruf, end=" ")
print()

# Dict (iterasi kunci)
profil = {"nama": "Dimas", "umur": 20}
for kunci in iter(profil):
    print("Kunci:", kunci)

# Menghasilkan pasangan kunci-nilai dengan .items()
for k, v in profil.items():
    print(f"{k} -> {v}")


"""
5. MODUL itertools - Pabrik Iterator Bawaan
"""

print("\n--- itertools ---")
import itertools

# count(): hitung tak hingga (gunakan islice untuk membatasi)
for i in itertools.islice(itertools.count(0, 5), 5):
    print(i, end=" ")           # 0 5 10 15 20
print()

# cycle(): mengulang elemen selamanya
warna = itertools.cycle(["merah", "kuning", "hijau"])
for _ in range(5):
    print(next(warna), end=" ")  # merah kuning hijau merah kuning
print()

# repeat(): mengulang nilai
for i in itertools.repeat("A", 3):
    print(i, end=" ")            # A A A
print()

# chain(): menggabungkan iterable
gabung = list(itertools.chain([1, 2], [3, 4], [5]))
print("chain:", gabung)          # [1, 2, 3, 4, 5]

# permutations(): permutasi
for p in itertools.permutations("ABC", 2):
    print(p, end=" ")
print()


"""
6. CONTOH PROGRAM: Generator Kombinasi Password
"""

print("\n=== GENERATOR KOMBINASI (PROGRAM) ===")

import random

def generate_password(panjang=8):
    """Menghasilkan password acak."""
    karakter = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    hasil = ""
    for _ in range(panjang):
        hasil += random.choice(karakter)
    return hasil

# Buat 5 password (pakai iterator & reuse)
pwd = itertools.repeat(None, 5)
for i, _ in enumerate(pwd, start=1):
    print(f"Password {i}: {generate_password(12)}")


"""
7. CHAINING ITERATOR DENGAN GENERATOR
Iterator bisa digabung dengan generator untuk pipeline data.
"""

print("\n--- Pipeline Iterator ---")

def aliran_angka(maks):
    """Generator: aliran angka."""
    for i in range(1, maks + 1):
        yield i

def filter_genap(generator):
    """Generator: filter bilangan genap."""
    for angka in generator:
        if angka % 2 == 0:
            yield angka

def pangkat_tiga(generator):
    """Generator: pangkat tiga."""
    for angka in generator:
        yield angka ** 3

# Bangun pipeline: angka 1..20 -> genap -> pangkat 3
hasil = list(pangkat_tiga(filter_genap(aliran_angka(20))))
print(hasil)


# TUGAS LATIHAN:
# 1. Buat class iterator 'Deret' yang menghasilkan kelipatan 3.
# 2. Buat iterator yang membalik string (gem, em, m...).
# 3. Jelaskan perbedaan iterable dan iterator dengan contoh kode.
