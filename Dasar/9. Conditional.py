# ==============================================================================
# CONDITIONAL STATEMENTS IN PYTHON (Percabangan / Kondisi)
# ==============================================================================
# Percabangan digunakan untuk mengambil keputusan berdasarkan kondisi.
# Konsepnya seperti rambu lalu lintas: jika lampu merah, berhenti;
# jika hijau, jalan. Python menyediakan: if, elif, else.
# ==============================================================================

"""
1. IF STATEMENT (Jika)
Blok kode hanya dieksekusi jika kondisi bernilai True.
"""

umur = 20
if umur >= 17:
    print("Kamu sudah cukup umur untuk membuat KTP.")


"""
2. IF-ELSE (Jika - Jika Tidak)
Jika kondisi True, jalankan blok if. Jika False, jalankan blok else.
"""

nilai = 72
if nilai >= 75:
    print("Kelulusan : LULUS")
else:
    print("Kelulusan : TIDAK LULUS")


"""
3. IF-ELIF-ELSE (Banyak Kondisi)
elif adalah singkatan dari 'else if'. Kondisi dicek dari atas ke bawah.
"""

nilai_huruf = 85
if nilai_huruf >= 90:
    predikat = "A"
elif nilai_huruf >= 80:
    predikat = "B"
elif nilai_huruf >= 70:
    predikat = "C"
elif nilai_huruf >= 60:
    predikat = "D"
else:
    predikat = "E"

print(f"Nilai {nilai_huruf} mendapat predikat {predikat}")


"""
4. OPERATOR LOGIKA DALAM KONDISI (and, or, not)
"""

# and : SEMUA kondisi harus True
username = "admin"
password = "12345"
if username == "admin" and password == "12345":
    print("Login berhasil (menggunakan and)")

# or : minimal SALAH SATU kondisi True
hari = "Sabtu"
if hari == "Sabtu" or hari == "Minggu":
    print("Ini hari libur (menggunakan or)")

# not : membalikkan kondisi
cuaca_hujan = False
if not cuaca_hujan:
    print("Boleh keluar rumah tanpa payung")


"""
5. OPERATOR IN DAN PERBANDINGAN BERANTAI
"""

daftar_barang = ["apel", "mangga", "jeruk"]
item = "mangga"
if item in daftar_barang:
    print(f"{item} tersedia di daftar")

# Perbandingan berantai
x = 25
if 10 <= x <= 30:
    print(f"{x} berada di antara 10 dan 30")


"""
6. TERNARY OPERATOR (If-Else dalam Satu Baris)
"""

umur_user = 19
status = "Dewasa" if umur_user >= 17 else "Anak-anak"
print(f"Status: {status}")

# Sama dengan:
# if umur_user >= 17:
#     status = "Dewasa"
# else:
#     status = "Anak-anak"


"""
7. NESTED IF (If di dalam If)
"""

username = "admin"
password = "rahasia"
sudah_verifikasi = True

if username == "admin":
    if password == "rahasia":
        if sudah_verifikasi:
            print("Akses penuh diberikan!")
        else:
            print("Verifikasi email dulu!")
    else:
        print("Password salah!")
else:
    print("Username tidak ditemukan!")


"""
8. CONTOH PROGRAM: Penentu Kategori Usia & Tiket
"""

print("\n=== PROGRAM KATEGORI USIA ===")
usia = int(input("Masukkan usia kamu: "))

if usia < 0:
    print("Usia tidak valid!")
elif usia <= 5:
    kategori = "Balita"
    harga_tiket = 0
elif usia <= 12:
    kategori = "Anak-anak"
    harga_tiket = 25000
elif usia <= 17:
    kategori = "Remaja"
    harga_tiket = 35000
elif usia <= 60:
    kategori = "Dewasa"
    harga_tiket = 50000
else:
    kategori = "Lansia"
    harga_tiket = 25000

print(f"Kategori: {kategori}")
if harga_tiket == 0:
    print("Tiket: GRATIS")
else:
    print(f"Harga tiket: Rp{harga_tiket:,}")

# Cek diskon hari Selasa (ternary)
hari_ini = input("Hari apa sekarang? (contoh: Selasa): ")
harga_akhir = harga_tiket * 0.8 if hari_ini.lower() == "selasa" else harga_tiket
if harga_akhir != harga_tiket:
    print(f"Diskon Selasa! Harga jadi: Rp{harga_akhir:,.0f}")

