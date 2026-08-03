# ==============================================================================
# MODUL MATEMATIKA UTILS (Modul Kustom)
# ==============================================================================
# Modul ini dibuat sebagai contoh cara membuat modul Python sendiri.
# Bisa di-import ke file lain menggunakan:
#   import matematika_utils as m
#   m.tambah(5, 3)
# ==============================================================================

import math


def tambah(a, b):
    """Menjumlahkan dua angka."""
    return a + b


def kurang(a, b):
    """Mengurangkan dua angka."""
    return a - b


def kali(a, b):
    """Mengalikan dua angka."""
    return a * b


def bagi(a, b):
    """Membagi dua angka. Mengembalikan None jika b = 0."""
    if b == 0:
        return None
    return a / b


def pangkat(a, b):
    """Menghitung a pangkat b."""
    return a ** b


def luas_lingkaran(r):
    """Menghitung luas lingkaran dengan jari-jari r."""
    return math.pi * r ** 2


def keliling_lingkaran(r):
    """Menghitung keliling lingkaran dengan jari-jari r."""
    return 2 * math.pi * r


def faktorial(n):
    """Menghitung faktorial n!"""
    return math.factorial(n)


# Guard: hanya berjalan saat file ini dijalankan langsung
if __name__ == "__main__":
    print("=== Tes Modul Matematika Utils ===")
    print("tambah(5,3):", tambah(5, 3))
    print("kali(4,6):", kali(4, 6))
    print("luas_lingkaran(7):", luas_lingkaran(7))
    print("faktorial(5):", faktorial(5))
    print("Modul berjalan sebagai skrip utama.")
