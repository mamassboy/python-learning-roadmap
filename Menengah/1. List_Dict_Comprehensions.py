# ==============================================================================
# LIST & DICT COMPREHENSIONS (Pemahaman List & Dict)
# ==============================================================================
# Comprehension adalah cara singkat & elegan untuk membuat list, dict, atau set
# dalam satu baris. Ini menggantikan loop + append yang panjang.
# ==============================================================================


"""
1. LIST COMPREHENSION DASAR
Pola umum: [ekspresi for item in iterable]
"""

# Cara biasa (tanpa comprehension)
kuadrat_lambat = []
for i in range(1, 6):
    kuadrat_lambat.append(i ** 2)
print("Cara biasa:", kuadrat_lambat)

# Dengan comprehension
kuadrat = [i ** 2 for i in range(1, 6)]
print("Comprehension:", kuadrat)


"""
2. MENAMBAH KONDISI (if)
Pola: [ekspresi for item in iterable if kondisi]
"""

# Ambil hanya bilangan genap
genap = [x for x in range(1, 21) if x % 2 == 0]
print("Genap 1-20:", genap)

# Panjang kata lebih dari 4 huruf
kata_kata = ["apel", "mangga", "jeruk", "nanas", "pir"]
panjang = [k for k in kata_kata if len(k) > 4]
print("Kata > 4 huruf:", panjang)


"""
3. ELSE DALAM COMPREHENSION (if-else)
Pola: [ekspresi_if if kondisi else ekspresi_else for item in iterable]
"""

# Ubah bilangan tanpa aturan dikurangi, aturan
angka_list = [1, 2, 3, 4, 5]
label = ["genap" if x % 2 == 0 else "ganjil" for x in angka_list]
print("Label:", label)         # ['ganjil', 'genap', 'ganjil', 'genap', 'ganjil']


"""
4. MULTI-LOOP (Nested Loop dalam Comprehension)
"""

# Semua kombinasi dua dadu [1..6] x [1..6]
kombinasi = [(i, j) for i in range(1, 7) for j in range(1, 7)]
print("Kombinasi dadu (6x6):", len(kombinasi), "pasang")
print("Contoh:", kombinasi[:5])


"""
5. MEMPROSES DATA STRING
"""

nama_list = ["  dimas  ", "SITI", "budi"]
# Bersihkan spasi, jadikan judul sesuai aturan (pakai upper jika 4 huruf)
bersih = [n.strip().title() for n in nama_list]
print("Nama dibersihkan:", bersih)


"""
6. DICT COMPREHENSION
Pola: {kunci_ekspresi: nilai_ekspresi for item in iterable}
"""

# Membuat dict angka -> kuadratnya
kuadrat_dict = {x: x ** 2 for x in range(1, 6)}
print("Dict kuadrat:", kuadrat_dict)

# Membuat dict dari dua list
buah = ["apel", "mangga", "jeruk"]
harga = [5000, 15000, 8000]
harga_buah = {k: v for k, v in zip(buah, harga)}
print("Harga buah:", harga_buah)

# Filtering dalam dict
nilai_murid = {"Dimas": 90, "Siti": 75, "Budi": 60, "Ana": 88}
lulus = {nama: nilai for nama, nilai in nilai_murid.items() if nilai >= 75}
print("Siswa lulus:", lulus)


"""
7. SET COMPREHENSION
"""

kalimat = "belajar python itu menyenangkan"
huruf_vokal = {h for h in kalimat if h in "aeiou"}
print("Huruf vokal unik:", huruf_vokal)


"""
8. PERBANDINGAN KINERJA / KETERBACAAN

CARA BIASA:
hasil = []
for i in range(10):
    if i % 2 == 0:
        hasil.append(i ** 3)

COMPREHENSION:
hasil = [i ** 3 for i in range(10) if i % 2 == 0]

Hasilnya sama. Comprehension lebih ringkas dan cepat.
"""


"""
9. CONTOH PROGRAM: Analisis Nilai Kelas dengan Comprehension
"""

print("\n=== ANALISIS NILAI KELAS ===")
data_nilai = {        # nama_siswa: [nilai uts, uas]
    "Dimas": [80, 90],
    "Siti": [75, 82],
    "Budi": [65, 55],
    "Ana": [88, 92],
    "Rizky": [70, 78],
}

# Rata-rata tiap siswa
rata_siswa = {nama: sum(nilai) / len(nilai) for nama, nilai in data_nilai.items()}
print("Rata-rata per siswa:", rata_siswa)

# Siswa yang rata-ratanya lulus (>= 75)
lulus_final = {nama: rata for nama, rata in rata_siswa.items() if rata >= 75}
print("Siswa lulus:", lulus_final)

# Rata-rata kelas
rata_kelas = sum(rata_siswa.values()) / len(rata_siswa)
print(f"Rata-rata kelas: {rata_kelas:.2f}")

# Urutkan siswa berdasarkan nilai (tertinggi ke terendah)
peringkat = sorted(rata_siswa.items(), key=lambda x: x[1], reverse=True)
print("Peringkat:")
for i, (nama, nilai) in enumerate(peringkat, start=1):
    print(f"{i}. {nama}: {nilai:.1f}")


# TUGAS LATIHAN:
# 1. Buat [x**2 for x in range(1,11)] yang hanya bilangan ganjil.
# 2. Buat dict {kata: len(kata)} dari list kata-kata.
# 3. Buat list berisi angka yang bisa dibagi 3 dan 5 dari 1-100.
