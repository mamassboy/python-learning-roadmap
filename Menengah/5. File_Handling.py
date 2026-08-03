# ==============================================================================
# FILE HANDLING IN PYTHON (Mengelola File)
# ==============================================================================
# Python bisa membaca, menulis, menambah, dan mengelola file.
# Bayangkan file seperti buku catatan: kamu bisa membuka, menulis,
# membaca, atau menambah halaman.
# ==============================================================================


"""
1. MEMBUKA FILE DENGAN open()
Mode pembukaan file:
- "r"  : read (membaca) - DEFAULT
- "w"  : write (menulis, HAPUS isi lama!)
- "a"  : append (menambah di akhir)
- "r+" : read + write
- "x"  : membuat file baru (error jika sudah ada)
"""


"""
2. MENULIS FILE (Mode "w")
"""

# Menulis file baru (jika sudah ada, isinya ditimpa/hapus)
with open("catatan.txt", "w", encoding="utf-8") as file:
    file.write("Baris pertama\n")
    file.write("Baris kedua\n")
    file.writelines(["Baris ketiga\n", "Baris keempat\n"])

print("File catatan.txt berhasil ditulis.")


"""
3. MEMBACA FILE (Mode "r")
"""

print("\n--- Membaca seluruh isi ---")
with open("catatan.txt", "r", encoding="utf-8") as file:
    isi = file.read()
print(isi)

print("--- Membaca per baris ---")
with open("catatan.txt", "r", encoding="utf-8") as file:
    for baris in file:
        print(f"Baris: {baris.strip()}")


"""
4. APPEND (Menambah Isi, Mode "a")
"""

with open("catatan.txt", "a", encoding="utf-8") as file:
    file.write("Baris kelima (ditambahkan)\n")

with open("catatan.txt", "r", encoding="utf-8") as file:
    print(file.read())


"""
5. WITH STATEMENT (Context Manager)
'with' otomatis menutup file setelah selesai, bahkan jika terjadi error.
Ini adalah cara TERBAIK membuka file. Jangan pakai open() manual tanpa with.
"""

# Tanpa with (harus tutup manual)
file = open("catatan.txt", "r", encoding="utf-8")
print(file.readline())
file.close()  # jangan lupa!

# Dengan with (otomatis tertutup)
with open("catatan.txt", "r", encoding="utf-8") as f:
    print(f.readline())


"""
6. MENANGANI ERROR FILE
"""

print("\n--- Menangani FileNotFoundError ---")
try:
    with open("file_tidak_ada.txt", "r") as f:
        print(f.read())
except FileNotFoundError:
    print("File tidak ditemukan!")
except PermissionError:
    print("Tidak punya izin membaca file.")
except Exception as e:
    print(f"Error lain: {e}")


"""
7. BEKERJA DENGAN PATH & DIREKTORI
"""

import os

# Cek apakah file ada
print("catatan.txt ada?", os.path.exists("catatan.txt"))

# Buat folder
os.makedirs("data_output", exist_ok=True)
print("Folder data_output dibuat.")

# List file dalam folder
print("File dalam folder ini:")
for nama_file in os.listdir("."):
    print("-", nama_file)

# Rename file
if os.path.exists("catatan.txt"):
    os.replace("catatan.txt", "data_output/catatan.txt")
    print("\ncatatan.txt dipindah ke data_output/")

# Hapus file
# os.remove("data_output/catatan.txt")
# print("File dihapus.")


"""
8. MENYIMPAN & MEMBACA DATA STRUKTUR (JSON)
Cara praktis menyimpan data list/dict agar bisa dibaca lagi nanti.
"""

import json

print("\n--- Menyimpan data ke JSON ---")
data_mahasiswa = {
    "nama": "Dimas",
    "umur": 20,
    "prodi": "Informatika",
    "nilai": [85, 90, 78]
}

with open("data_output/mahasiswa.json", "w", encoding="utf-8") as f:
    json.dump(data_mahasiswa, f, indent=4, ensure_ascii=False)
print("Data disimpan ke mahasiswa.json")

with open("data_output/mahasiswa.json", "r", encoding="utf-8") as f:
    data_baca = json.load(f)
print("Data dibaca kembali:")
print(data_baca)


"""
9. MENYIMPAN DATA DENGAN CSV
"""

print("\n--- Menulis CSV ---")
with open("data_output/nilai.csv", "w", encoding="utf-8") as f:
    f.write("nama,mtk,ipa,bing\n")
    f.write("Dimas,85,90,78\n")
    f.write("Siti,75,80,88\n")
    f.write("Budi,60,70,65\n")
print("CSV ditulis.")

import csv
with open("data_output/nilai.csv", "r", encoding="utf-8") as f:
    pembaca = csv.DictReader(f)
    print("\nIsi CSV:")
    for baris in pembaca:
        print(baris)


"""
10. CONTOH PROGRAM: Buku Alamat Sederhana
"""

print("\n=== PROGRAM BUKU ALAMAT (JSON) ===")
NAMA_FILE = "data_output/kontak.json"

# Muat data yang sudah ada
try:
    with open(NAMA_FILE, "r", encoding="utf-8") as f:
        kontak = json.load(f)
except FileNotFoundError:
    kontak = {}

while True:
    print("\n1. Tambah kontak")
    print("2. Lihat kontak")
    print("3. Hapus kontak")
    print("4. Keluar")
    pilihan = input("Pilih: ")

    if pilihan == "1":
        nama = input("Nama: ").strip()
        telepon = input("Telepon: ").strip()
        kontak[nama] = telepon
        with open(NAMA_FILE, "w", encoding="utf-8") as f:
            json.dump(kontak, f, indent=4, ensure_ascii=False)
        print("Kontak disimpan!")
    elif pilihan == "2":
        if not kontak:
            print("Belum ada kontak.")
        else:
            print("\n--- Daftar Kontak ---")
            for nama, telepon in kontak.items():
                print(f"{nama}: {telepon}")
    elif pilihan == "3":
        nama = input("Nama yang dihapus: ").strip()
        if nama in kontak:
            del kontak[nama]
            with open(NAMA_FILE, "w", encoding="utf-8") as f:
                json.dump(kontak, f, indent=4, ensure_ascii=False)
            print("Kontak dihapus.")
        else:
            print("Kontak tidak ditemukan.")
    elif pilihan == "4":
        print("Terima kasih!")
        break
    else:
        print("Pilihan tidak valid.")
