# ==============================================================================
# PROYEK 3: MANAJEMEN KONTAK (CRUD)
# ==============================================================================
# Menerapkan: dict, list, file handling (JSON), fungsi, error handling
# ==============================================================================

import json
import os

FILE = "data_output/daftar_kontak.json"


def muat_kontak():
    """Memuat data kontak dari file JSON."""
    if os.path.exists(FILE):
        with open(FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def simpan_kontak(kontak):
    """Menyimpan data kontak ke file JSON."""
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(kontak, f, indent=4)


def tambah_kontak(kontak):
    nama = input("Nama: ")
    telepon = input("Telepon: ")
    email = input("Email: ")
    kontak.append({"nama": nama, "telepon": telepon, "email": email})
    simpan_kontak(kontak)
    print(f"Kontak '{nama}' berhasil ditambahkan.")


def lihat_kontak(kontak):
    if not kontak:
        print("Daftar kontak kosong.")
        return
    print("\n--- Daftar Kontak ---")
    for i, k in enumerate(kontak, 1):
        print(f"{i}. {k['nama']} - {k['telepon']} - {k['email']}")


def cari_kontak(kontak):
    kata = input("Cari nama: ").lower()
    hasil = [k for k in kontak if kata in k["nama"].lower()]
    if hasil:
        for k in hasil:
            print(f"{k['nama']} - {k['telepon']} - {k['email']}")
    else:
        print("Tidak ditemukan.")


def hapus_kontak(kontak):
    lihat_kontak(kontak)
    try:
        idx = int(input("Nomor kontak yang dihapus: ")) - 1
        if 0 <= idx < len(kontak):
            hapus = kontak.pop(idx)
            simpan_kontak(kontak)
            print(f"Kontak '{hapus['nama']}' dihapus.")
        else:
            print("Nomor tidak valid.")
    except ValueError:
        print("Input harus angka.")


def main():
    kontak = muat_kontak()
    print("=" * 40)
    print("      MANAJEMEN KONTAK")
    print("=" * 40)

    while True:
        print("\n1. Tambah kontak")
        print("2. Lihat semua")
        print("3. Cari kontak")
        print("4. Hapus kontak")
        print("5. Keluar")
        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            tambah_kontak(kontak)
        elif pilihan == "2":
            lihat_kontak(kontak)
        elif pilihan == "3":
            cari_kontak(kontak)
        elif pilihan == "4":
            hapus_kontak(kontak)
        elif pilihan == "5":
            print("Terima kasih! Sampai jumpa.")
            break
        else:
            print("Pilihan tidak valid.")


if __name__ == "__main__":
    main()
