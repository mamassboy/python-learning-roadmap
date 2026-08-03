# ==============================================================================
# MINI PROJECTS - Proyek Akhir Pembelajaran Python
# ==============================================================================
# Proyek-proyek ini menggabungkan SEMUA materi:
# Dasar (variabel, kondisi, loop, fungsi, struktur data) +
# Menengah (OOP, error handling, file, modul) +
# Lanjutan (decorator, generator, context manager)
#
# Setiap proyek berdiri sendiri. Jalankan satu per satu dengan
# mengubah variabel PROYEK di bawah.
# ==============================================================================

# ============================================================
# PILIH PROYEK YANG INGIN DIJALANKAN (A-F)
# ============================================================
PROYEK = "A"   # Ganti huruf ini untuk menjalankan proyek lain


"""
PROYEK A: TEBAK ANGKA (Dasar + loop + random)
"""
def proyek_A():
    import random
    print("=== TEBAK ANGKA (1-100) ===")
    angka_rahasia = random.randint(1, 100)
    percobaan = 0
    while True:
        try:
            tebakan = int(input("Tebakan kamu: "))
        except ValueError:
            print("Masukkan angka yang valid!")
            continue
        percobaan += 1
        if tebakan < angka_rahasia:
            print("Terlalu kecil!")
        elif tebakan > angka_rahasia:
            print("Terlalu besar!")
        else:
            print(f"BENAR! Angkanya {angka_rahasia} dalam {percobaan} percobaan.")
            break


"""
PROYEK B: MANAJEMEN NILAI SISWA (Struktur data + function + file JSON)
"""
def proyek_B():
    import json, os
    FILE = "data_output/nilai_siswa.json"

    def muat_data():
        if os.path.exists(FILE):
            with open(FILE, "r") as f:
                return json.load(f)
        return {}

    def simpan_data(data):
        with open(FILE, "w") as f:
            json.dump(data, f, indent=4)

    data = muat_data()
    print(f"=== MANAJEMEN NILAI SISWA ({len(data)} data) ===")
    while True:
        print("\n1. Tambah nilai")
        print("2. Lihat semua")
        print("3. Cari siswa")
        print("4. Hitung rata-rata kelas")
        print("5. Keluar")
        pilihan = input("Pilih: ")
        if pilihan == "1":
            nama = input("Nama: ")
            try:
                nilai = float(input("Nilai: "))
            except ValueError:
                print("Nilai tidak valid!")
                continue
            data[nama] = nilai
            simpan_data(data)
            print("Tersimpan!")
        elif pilihan == "2":
            for nama, nilai in data.items():
                print(f"  {nama}: {nilai}")
        elif pilihan == "3":
            nama = input("Cari: ")
            if nama in data:
                print(f"{nama}: {data[nama]}")
            else:
                print("Tidak ditemukan.")
        elif pilihan == "4":
            if data:
                rata = sum(data.values()) / len(data)
                print(f"Rata-rata kelas: {rata:.2f}")
            else:
                print("Belum ada data.")
        elif pilihan == "5":
            print("Selesai!")
            break


"""
PROYEK C: BANK SEDERHANA (OOP + Encapsulation)
"""
def proyek_C():
    class Rekening:
        def __init__(self, nama, saldo_awal=0):
            self.nama = nama
            self.__saldo = saldo_awal

        @property
        def saldo(self):
            return self.__saldo

        def setor(self, jumlah):
            if jumlah > 0:
                self.__saldo += jumlah
                print(f"Setor Rp{jumlah:,}. Saldo: Rp{self.__saldo:,}")
            else:
                print("Jumlah tidak valid.")

        def tarik(self, jumlah):
            if 0 < jumlah <= self.__saldo:
                self.__saldo -= jumlah
                print(f"Tarik Rp{jumlah:,}. Saldo: Rp{self.__saldo:,}")
            else:
                print("Saldo tidak cukup!")

        def __str__(self):
            return f"Rekening {self.nama}: Rp{self.__saldo:,}"

    print("=== BANK SEDERHANA ===")
    nama = input("Nama pemilik rekening: ")
    rek = Rekening(nama, 100000)
    print(rek)
    while True:
        print("\n1. Setor")
        print("2. Tarik")
        print("3. Lihat saldo")
        print("4. Keluar")
        pilihan = input("Pilih: ")
        if pilihan == "1":
            jumlah = float(input("Jumlah setor: "))
            rek.setor(jumlah)
        elif pilihan == "2":
            jumlah = float(input("Jumlah tarik: "))
            rek.tarik(jumlah)
        elif pilihan == "3":
            print(rek)
        elif pilihan == "4":
            print("Terima kasih!")
            break
        else:
            print("Pilihan tidak valid.")


"""
PROYEK D: TO-DO LIST (File + JSON + CRUD)
"""
def proyek_D():
    import json, os
    FILE = "data_output/todo.json"

    def muat():
        if os.path.exists(FILE):
            with open(FILE, "r") as f:
                return json.load(f)
        return []

    def simpan(todo):
        with open(FILE, "w") as f:
            json.dump(todo, f, indent=4)

    todo = muat()
    print("=== TO-DO LIST ===")
    while True:
        print("\n1. Tambah task")
        print("2. Tandai selesai")
        print("3. Hapus task")
        print("4. Lihat semua")
        print("5. Keluar")
        pilihan = input("Pilih: ")
        if pilihan == "1":
            task = input("Deskripsi task: ")
            todo.append({"task": task, "selesai": False})
            simpan(todo)
            print("Ditambahkan.")
        elif pilihan == "2":
            for i, t in enumerate(todo, 1):
                status = "[x]" if t["selesai"] else "[ ]"
                print(f"{i}. {status} {t['task']}")
            try:
                idx = int(input("Nomor task selesai: ")) - 1
                todo[idx]["selesai"] = True
                simpan(todo)
            except (ValueError, IndexError):
                print("Nomor tidak valid.")
        elif pilihan == "3":
            for i, t in enumerate(todo, 1):
                print(f"{i}. {t['task']}")
            try:
                idx = int(input("Nomor yang dihapus: ")) - 1
                todo.pop(idx)
                simpan(todo)
            except (ValueError, IndexError):
                print("Nomor tidak valid.")
        elif pilihan == "4":
            if not todo:
                print("Kosong.")
            for i, t in enumerate(todo, 1):
                status = "[x]" if t["selesai"] else "[ ]"
                print(f"{i}. {status} {t['task']}")
        elif pilihan == "5":
            print("Selesai!")
            break


"""
PROYEK E: KONVERTER SUHU (Error handling + fungsi)
"""
def proyek_E():
    def konversi(nilai, dari, ke):
        if dari == "C" and ke == "F":
            return (nilai * 9 / 5) + 32
        if dari == "C" and ke == "K":
            return nilai + 273.15
        if dari == "F" and ke == "C":
            return (nilai - 32) * 5 / 9
        if dari == "F" and ke == "K":
            return (nilai - 32) * 5 / 9 + 273.15
        if dari == "K" and ke == "C":
            return nilai - 273.15
        if dari == "K" and ke == "F":
            return (nilai - 273.15) * 9 / 5 + 32
        return nilai

    print("=== KONVERTER SUHU ===")
    print("Satuan: C (Celcius), F (Fahrenheit), K (Kelvin)")
    try:
        nilai = float(input("Nilai suhu: "))
        dari = input("Dari (C/F/K): ").upper()
        ke = input("Ke (C/F/K): ").upper()
        if dari not in "CFK" or ke not in "CFK":
            print("Satuan tidak valid!")
            return
        print(f"{nilai} {dari} = {konversi(nilai, dari, ke):.2f} {ke}")
    except ValueError:
        print("Nilai harus angka!")


"""
PROYEK F: GENERATOR LAPORAN (Decorator + generator + context manager)
"""
def proyek_F():
    import time
    from contextlib import contextmanager
    from functools import wraps

    def timer(fungsi):
        @wraps(fungsi)
        def pembungkus(*args, **kwargs):
            mulai = time.time()
            hasil = fungsi(*args, **kwargs)
            print(f"  (Dihasilkan dalam {(time.time()-mulai):.3f} detik)")
            return hasil
        return pembungkus

    @contextmanager
    def catat(nama_aktivitas):
        print(f"[LOG] Mulai {nama_aktivitas}...")
        try:
            yield
        finally:
            print(f"[LOG] Selesai {nama_aktivitas}.")

    def gen_baris(total):
        for i in range(1, total + 1):
            yield f"Baris laporan ke-{i}"

    @timer
    def buat_laporan(jumlah_baris):
        with catat("membuat laporan"):
            data = list(gen_baris(jumlah_baris))
            with open("data_output/laporan.txt", "w", encoding="utf-8") as f:
                for baris in data:
                    f.write(baris + "\n")
        return f"Laporan selesai: {len(data)} baris."

    print("=== GENERATOR LAPORAN ===")
    jumlah = int(input("Jumlah baris laporan: "))
    print(buat_laporan(jumlah))


# ============================================================
# MENJALANKAN PROYEK YANG DIPILIH
# ============================================================
if __name__ == "__main__":
    pilihan_proyek = {
        "A": proyek_A,
        "B": proyek_B,
        "C": proyek_C,
        "D": proyek_D,
        "E": proyek_E,
        "F": proyek_F,
    }
    fungsi = pilihan_proyek.get(PROYEK.upper())
    if fungsi:
        fungsi()
    else:
        print("Proyek tidak valid. Pilih A sampai F.")
