# ==============================================================================
# INPUT & OUTPUT IN PYTHON (Input dan Output)
# ==============================================================================
# OUTPUT  : Menampilkan hasil ke layar  -> menggunakan print()
# INPUT   : Menerima data dari pengguna -> menggunakan input()
# ==============================================================================

"""
1. OUTPUT DENGAN print()
print() digunakan untuk menampilkan teks atau nilai ke layar.
"""

print("Hello, ini teks biasa")

# Mencetak beberapa nilai sekaligus (dipisah koma => otomatis diberi spasi)
nama = "Budi"
umur = 20
print("Nama:", nama, "Umur:", umur)

# Mencetak dengan pemisah khusus menggunakan parameter 'sep'
print("2026", "01", "15", sep="-")    # Output: 2026-01-15

# Mencetak tanpa pindah baris baru menggunakan parameter 'end'
print("Belajar", end=" ")
print("Python", end="!\n")            # Output: Belajar Python!

# Menggunakan escape character
# \n = baris baru, \t = tab, \\ = garis miring, \" = tanda kutip
print("Baris pertama\nBaris kedua")
print("Kanan\t\tKiri")


"""
2. INPUT DENGAN input()
input() digunakan untuk menerima data dari keyboard.
PENTING: Semua hasil input() SELALU berbentuk STRING (teks)!
"""

# Menerima input sederhana
nama_user = input("Siapa nama kamu? ")
print("Halo,", nama_user, "! Senang bertemu denganmu.")

# Input angka perlu diubah dulu dengan int() atau float()
umur_user = int(input("Berapa umurmu? "))
tahun_depan = umur_user + 1
print("Tahun depan umurmu:", tahun_depan)


"""
3. FORMAT STRING (f-string)
Cara modern untuk menggabungkan teks dan variabel.
Cukup tulis huruf 'f' di depan string, lalu gunakan {nama_variabel}.
"""

nama_mahasiswa = "Siti"
nilai = 95.5
prodi = "Informatika"

# f-string biasa
print(f"{nama_mahasiswa} mendapat nilai {nilai} di prodi {prodi}")

# Membatasi angka desimal dengan :.2f
print(f"Nilai kamu: {nilai:.2f}")

# Menambahkan angka nol di depan dengan :0Xd
jumlah = 7
print(f"Nomor antrean: {jumlah:03d}")   # Output: 007

# Menambahkan koma pada ribuan
harga = 1500000
print(f"Harga: {harga:,}")              # Output: 1,500,000


"""
4. CARA LAMA FORMAT STRING (Tidak Disarankan, tapi perlu dikenal)
"""

# Menggunakan % (percent formatting)
nama_lama = "Andi"
print("%s adalah programmer." % nama_lama)

# Menggunakan .format()
hobi = "coding"
print("Hobiku adalah {}.".format(hobi))


"""
5. CONTOH PROGRAM LENGKAP: Profil Singkat Pengguna
Gabungan antara input, output, dan f-string.
"""

print("\n=== PROGRAM PROFIL PENGGUNA ===")
nama_lengkap = input("Nama lengkap: ")
usia = int(input("Usia: "))
tinggi = float(input("Tinggi badan (cm): "))
kota = input("Kota tinggal: ")

print("\n=== HASIL PROFIL ===")
print(f"Nama   : {nama_lengkap}")
print(f"Usia   : {usia} tahun")
print(f"Tinggi : {tinggi:.1f} cm")
print(f"Kota   : {kota}")
print(f"Kesan  : {nama_lengkap} berusia {usia} tahun, tinggal di {kota}.")

