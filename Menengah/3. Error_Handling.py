# ==============================================================================
# ERROR HANDLING IN PYTHON (Penanganan Error / Exception)
# ==============================================================================
# Error (exception) terjadi saat program menemui masalah, contoh: membagi 0,
# mengakses index yang tidak ada, atau salah konversi input.
# Agar program tidak crash, kita 'tangkap' error dengan try-except.
# ==============================================================================


"""
1. JENIS ERROR UMUM
"""

# TypeError: operasi pada tipe yang tidak cocok
# int + string => TypeError
# print(1 + "satu")

# ValueError: nilai tidak valid untuk konversi
# int("abc") => ValueError

# ZeroDivisionError: pembagian dengan nol
# 10 / 0 => ZeroDivisionError

# IndexError: index di luar range list
# data[10] yang padahal len-nya 3 => IndexError

# KeyError: kunci tidak ada di dict
# data["x"] yang tidak ada => KeyError

# FileNotFoundError: file tidak ditemukan

# NameError: variabel belum didefinisikan


"""
2. TRY-EXCEPT (Menangkap Error)
"""

print("--- Try-Except ---")
try:
    angka = int(input("Masukkan angka: "))
    hasil = 100 / angka
    print(f"Hasil: {hasil}")
except ValueError:
    print("Error: Itu bukan angka yang valid!")
except ZeroDivisionError:
    print("Error: Tidak bisa membagi dengan nol!")
except Exception as e:
    print(f"Error tak terduga: {e}")


"""
3. TRY-EXCEPT-ELSE
else akan dijalankan jika TIDAK ada error.
"""

print("\n--- Try-Except-Else ---")
try:
    nilai = int(input("Nilai ujian (0-100): "))
    if nilai < 0 or nilai > 100:
        raise ValueError("Nilai harus antara 0-100!")
except ValueError as pesan_error:
    print(f"Terjadi error: {pesan_error}")
else:
    print(f"Nilai valid: {nilai}")
    if nilai >= 75:
        print("LULUS!")
    else:
        print("TIDAK LULUS")


"""
4. TRY-EXCEPT-FINALLY
finally SELALU dijalankan, baik error maupun tidak.
Sering dipakai untuk menutup file / koneksi.
"""

print("\n--- Try-Except-Finally ---")
try:
    print("Membuka koneksi database...")
    data = [1, 2, 3]
    index = int(input(f"Ambil index (0-{len(data)-1}): "))
    print(f"Data: {data[index]}")
except IndexError:
    print("Error: Index di luar jangkauan!")
finally:
    print("Menutup koneksi database... (selalu dieksekusi)")


"""
5. RAISE - Melempar Error Secara Sengaja
Raising digunakan untuk memvalidasi input atau membuat aturan.
"""

print("\n--- Raise ---")
def cek_usia(usia):
    if usia < 0:
        raise ValueError("Usia tidak boleh negatif!")
    if usia > 150:
        raise ValueError("Usia tidak masuk akal!")
    return "Usia valid"

try:
    u = int(input("Masukkan usia: "))
    print(cek_usia(u))
except ValueError as pesan:
    print(f"Error: {pesan}")


"""
6. EXCEPTION KUSTOM (Custom Exception)
Kita bisa membuat kelas error sendiri.
"""

print("\n--- Custom Exception ---")
class SaldoTidakCukupError(Exception):
    def __init__(self, saldo, jumlah):
        super().__init__(f"Saldo tidak cukup! Saldo: Rp{saldo:,}, "
                         f"Penarikan: Rp{jumlah:,}")
        self.saldo = saldo
        self.jumlah = jumlah

saldo = 50000
try:
    tarik = int(input("Masukkan jumlah penarikan: "))
    if tarik > saldo:
        raise SaldoTidakCukupError(saldo, tarik)
    saldo -= tarik
    print(f"Penarikan berhasil! Sisa saldo: Rp{saldo:,}")
except SaldoTidakCukupError as error:
    print(f"Transaksi GAGAL! {error}")


"""
7. PRAKTIK TERBAIK PENANGANAN ERROR
1. Jangan menangkap error terlalu luas tanpa alasan. 
2. Tangkap jenis error spesifik (ValueError, KeyError, dll).
3. Jangan gunakan try-except untuk kontrol alur normal.
4. Log atau tampilkan pesan error yang jelas.
"""


def baca_data_siswa():
    data = {
        "dimas": {"umur": 20, "kota": "Jakarta"},
        "siti": {"umur": 19, "kota": "Bandung"},
    }
    nama = input("Cari nama siswa: ").lower()
    try:
        info = data[nama]
        print(f"Nama: {nama.title()}")
        print(f"Umur: {info['umur']}")
        print(f"Kota: {info['kota']}")
    except KeyError:
        print("Maaf, siswa tidak ditemukan.")
    except Exception as error:
        print("Terjadi kesalahan:", error)


print("\n--- Program Baca Data Siswa ---")
baca_data_siswa()


# TUGAS LATIHIAN:
# 1. Buat program yang menangani input float (ValueError) dan pembagian 0.
# 2. Buat fungsi yang melempar ValueError jika kata kunci pendek (< 5 huruf).
# 3. Gunakan try-except-finally untuk simulasi buka-tutup file.
