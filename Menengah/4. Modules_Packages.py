# ==============================================================================
# MODULES & PACKAGES IN PYTHON (Modul & Paket)
# ==============================================================================
# Modul   = file .py berisi kode (fungsi, variabel, kelas) yang bisa dipakai ulang.
# Package = folder berisi beberapa modul (harus ada __init__.py).
#           Membantu mengorganisir kode menjadi bagian-bagian yang logis.
# ==============================================================================


"""
1. IMPORT MODUL BAWAAN PYTHON (Built-in)
"""

# import modul
import math
print("math.pi:", math.pi)
print("sqrt(16):", math.sqrt(16))

# import dengan alias
import random as rnd
print("Angka acak 1-10:", rnd.randint(1, 10))

# from modul import fungsi tertentu
from datetime import datetime
now = datetime.now()
print("Waktu sekarang:", now)

# from modul import * (semua - tidak disarankan untuk banyak)
from math import sqrt, factorial
print("sqrt(25):", sqrt(25))
print("factorial(5):", factorial(5))


"""
2. MODUL LAIN YANG SERING DIGUNAKAN
"""

import os
import sys
import json
import string

# os: operasi sistem (file, folder, path)
print("Folder saat ini:", os.getcwd())

# sys: sistem Python
print("Versi Python:", sys.version.split()[0])

# string: konstanta string
print("Huruf kecil:", string.ascii_lowercase[:5])

# json: format data (sangat penting untuk API)
data = {"nama": "Dimas", "umur": 20}
json_str = json.dumps(data)          # dict -> string JSON
print("JSON:", json_str)
balik = json.loads(json_str)         # string JSON -> dict
print("Balik ke dict:", balik["nama"])


"""
3. MEMBUAT MODUL SENDIRI
Buat file 'matematika_utils.py' di folder yang sama.
Bisa diimport dengan 'import matematika_utils' atau 'from ... import ...'
"""

# Contoh: import modul yang kita buat sendiri
import matematika_utils as m

print("\n--- Menggunakan Modul Sendiri ---")
print("Tambah:", m.tambah(5, 3))
print("Kurang:", m.kurang(10, 4))
print("Luas lingkaran r=7:", m.luas_lingkaran(7))


"""
4. MEMBUAT PAKET (FOLDER + __init__.py)
Struktur paket:
    paketku/
        __init__.py     # penanda bahwa ini adalah paket
        modul1.py
        modul2.py
"""

# Cara import dari paket:
# from paketku.modul1 import fungsi1
# import paketku.modul2 as m2


"""
5. MENAMPILKAN DAFTAR ISI MODUL
"""

print("\n--- Daftar fungsi math ---")
print([n for n in dir(math) if not n.startswith("_")])

print("\n--- Bantuan modul ---")
# help(math)  # buka untuk melihat dokumentasi lengkap


"""
6. GUARD: if __name__ == "__main__"
Baris ini memastikan kode hanya berjalan saat file dijalankan
langsung, bukan saat diimport. Sangat penting untuk modul.
"""

# Contoh di matematika_utils.py:
# def tambah(a, b):
#     return a + b
#
# if __name__ == "__main__":
#     # Kode test, hanya jalan saat file ini yang dijalankan
#     print(tambah(2, 3))   # 5


"""
7. CONTOH PROGRAM: Membuat Modul & Menggunakannya
"""

print("\n=== PROGRAM MENGGUNAKAN MODUL ===")
# Menggunakan modul buatan sendiri
radius = float(input("Masukkan jari-jari lingkaran: "))
luas = m.luas_lingkaran(radius)
keliling = m.keliling_lingkaran(radius)
print(f"Luas lingkaran: {luas:.2f}")
print(f"Keliling lingkaran: {keliling:.2f}")


# TUGAS LATIHAN:
# 1. Buat modul 'konversi.py' berisi fungsi suhu (C ke F, F ke C).
# 2. Buat paket 'bank' berisi modul 'rekening.py' dan 'transaksi.py'.
# 3. Import modul kustom dan gunakan fungsi-fungsinya.
