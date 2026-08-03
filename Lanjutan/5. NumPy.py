# ==============================================================================
# NUMPY - Komputasi Numerik di Python
# ==============================================================================
# NumPy adalah pustaka untuk perhitungan numerik dan array multidimensi.
# Jauh lebih cepat dari list Python untuk operasi matematika.
#
# PEMASANGAN:
#   pip install numpy
# ==============================================================================

import numpy as np


"""
1. MEMBUAT ARRAY NUMPY
"""

# Dari list
arr1 = np.array([1, 2, 3, 4, 5])
print("Array 1D:", arr1, "shape:", arr1.shape, "dtype:", arr1.dtype)

# Array 2D (matriks)
arr2 = np.array([[1, 2, 3], [4, 5, 6]])
print("\nArray 2D:")
print(arr2)
print("Shape:", arr2.shape)          # (2, 3) = 2 baris, 3 kolom

# Array 3D
arr3 = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
print("Shape 3D:", arr3.shape)       # (2, 2, 2)


"""
2. FUNGSI PEMBUATAN ARRAY UMUM
"""

print("\n--- Fungsi pembuatan array ---")

# zeros: semua nol
print("zeros(2,3):")
print(np.zeros((2, 3)))

# ones: semua satu
print("\nones(3):", np.ones(3))

# arange: seperti range()
print("arange(0,10,2):", np.arange(0, 10, 2))     # [0 2 4 6 8]

# linspace: n angka merata antara start-stop
print("linspace(0,1,5):", np.linspace(0, 1, 5))   # [0, 0.25, 0.5, 0.75, 1]

# eye: matriks identitas
print("\neye(3):")
print(np.eye(3))

# random: angka acak
np.random.seed(42)   # agar hasil konsisten
print("\nrandom(3):", np.random.rand(3))
print("randint(1,10,5):", np.random.randint(1, 10, 5))


"""
3. OPERASI ARITMATIKA (VECTORIZED - Tanpa Loop!)
"""

print("\n--- Operasi aritmatika ---")
a = np.array([1, 2, 3])
b = np.array([10, 20, 30])

print("a + b:", a + b)          # [11 22 33]
print("a * b:", a * b)          # [10 40 90]
print("a ** 2:", a ** 2)        # [1 4 9]
print("a + 10:", a + 10)        # [11 12 13] (broadcasting)


"""
4. BROADCASTING
Operasi antara array berbeda ukuran otomatis disesuaikan.
"""

print("\n--- Broadcasting ---")
# Skalar dikalikan ke semua elemen
m = np.array([[1, 2], [3, 4]])
print("m * 2:")
print(m * 2)

# Array baris ditambahkan ke setiap baris matriks
baris = np.array([10, 20])
print("\nm + baris:")
print(m + baris)


"""
5. INDEXING & SLICING ARRAY
"""

print("\n--- Indexing & Slicing ---")
arr = np.array([10, 20, 30, 40, 50])

print("Elemen ke-0:", arr[0])          # 10
print("Elemen ke-2:", arr[2])          # 30
print("Slicing 1:3:", arr[1:3])        # [20 30]
print("Index negatif:", arr[-1])       # 50

# Array 2D
matriks = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print("\nMatriks:")
print(matriks)
print("Baris 1:", matriks[0])             # [1 2 3]
print("Elemen [1,2]:", matriks[1, 2])     # 6
print("Kolom 2:", matriks[:, 1])          # [2 5 8]
print("Sub-matriks:", matriks[0:2, 1:3])  # [[2 3],[5 6]]


"""
6. OPERASI STATISTIK & REDUKSI
"""

print("\n--- Statistik ---")
data = np.array([85, 90, 78, 65, 92, 88])

print("Mean:", data.mean())
print("Median:", np.median(data))
print("Standar deviasi:", data.std())
print("Min:", data.min(), "Max:", data.max())
print("Jumlah:", data.sum())

# Per baris/kolom matriks
m2 = np.array([[1, 2], [3, 4]])
print("\nJumlah per baris:", m2.sum(axis=1))    # [3 7]
print("Jumlah per kolom:", m2.sum(axis=0))      # [4 6]


"""
7. RESHAPE & TRANSPOSE
"""

print("\n--- Reshape & Transpose ---")
arr_kecil = np.arange(1, 13)
print("Asli:", arr_kecil)

mat = arr_kecil.reshape(3, 4)     # 3 baris, 4 kolom
print("\nreshape(3,4):")
print(mat)

print("\nreshape(4,3):")
print(arr_kecil.reshape(4, 3))

print("\nTranspose mat:")
print(mat.T)


"""
8. BOOLEAN INDEXING (FILTER)
"""

print("\n--- Boolean indexing ---")
nilai = np.array([80, 55, 90, 60, 75])

lulus = nilai >= 75
print("Mask:", lulus)
print("Nilai lulus:", nilai[lulus])

# Gabungkan dengan operasi logika
n_and = nilai[(nilai >= 70) & (nilai <= 85)]
print("70-85:", n_and)


"""
9. PERBANDINGAN KINERJA: NumPy vs List Python
"""

print("\n--- Perbandingan Kinerja ---")
import time

besar = 1_000_000

# List Python
mulai = time.time()
list_py = [i ** 2 for i in range(besar)]
total_list = sum(list_py)
waktu_list = time.time() - mulai

# NumPy
mulai = time.time()
arr_np = np.arange(besar) ** 2
total_np = arr_np.sum()
waktu_np = time.time() - mulai

print(f"List Python: {total_list} ({waktu_list:.4f} detik)")
print(f"NumPy:       {total_np} ({waktu_np:.4f} detik)")
print(f"NumPy {waktu_list/waktu_np:.1f}x lebih cepat!")


"""
10. MATRIKS (PROGRAM): Sistem Persamaan Linear
"""

print("\n=== PROGRAM SISTEM PERSAMAAN ===")
# 3x + 2y = 12
# x + y = 5
# Solusi: x, y

A = np.array([[3, 2], [1, 1]])
B = np.array([12, 5])

solusi = np.linalg.solve(A, B)
print("Matriks A:")
print(A)
print("Vektor B:", B)
print("Solusi (x, y):", solusi)


# TUGAS LATIHAN:
# 1. Buat array 5x5 random, lalu hitung mean, min, max per kolom.
# 2. Buat array 1-100, filter yang habis dibagi 3 dan 5.
# 3. Hitung transpose dan perkalian dua matriks.
