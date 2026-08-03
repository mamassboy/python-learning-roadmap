# ==============================================================================
# CONTEXT MANAGERS IN PYTHON (Pengelola Konteks)
# ==============================================================================
# Context manager digunakan dengan statement 'with'.
# Fungsinya: mengelola SUMBER DAYA secara otomatis, contoh membuka & menutup file,
# mengunci thread, atau koneksi database.
#
# Bayangkan seperti kamar hotel: 'with' memastikan kamu SELALU membayar & 
# menyerahkan kunci kembali, meskipun ada kejadian tak terduga.
# ==============================================================================


"""
1. CONTEXT MANAGER PALING UMUM: with open(...)
"""

print("--- with open ---")

# 'with' otomatis menutup file setelah blok selesai (walau error)
with open("data_output/context_test.txt", "w", encoding="utf-8") as f:
    f.write("Percobaan context manager\n")
    f.write("Baris kedua\n")

# Membaca kembali
with open("data_output/context_test.txt", "r", encoding="utf-8") as f:
    isi = f.read()
print(isi)


"""
2. APA YANG TERJADI DI BALIK LAYAR dengan 'with'
'with' memanggil:
- __enter__() : dijalankan saat memasuki blok
- __exit__()  : dijalankan saat keluar blok (selalu, walau error)
"""

print("\n--- Protokol context manager ---")

class DemoContext:
    def __enter__(self):
        print(">>> __enter__ dipanggil (memasuki blok)")
        return "Nilai dari __enter__"

    def __exit__(self, exc_type, exc_value, traceback):
        print("<<< __exit__ dipanggil (keluar blok)")
        if exc_type:
            print(f"     Ada error: {exc_type.__name__}: {exc_value}")
        print("     Resource ditutup!")
        return False

with DemoContext() as nilai:
    print(f"Di dalam blok, nilai = {nilai}")


"""
3. MENANGANI ERROR DILUAR BIASA (exc_type, exc_value, traceback)
Jika __exit__ mengembalikan True, error ditelan (tidak menyebar).
"""

print("\n--- Error di dalam context manager ---")

class PengelolaError:
    def __enter__(self):
        print("Masuk.")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        if exc_type:
            print(f"Menangkap: {exc_type.__name__}")
        return True     # menelan error

with PengelolaError():
    print("Sebelum error")
    x = 1 / 0           # ZeroDivisionError
    print("Baris ini tidak jalan")

print("Eksekusi berlanjut setelah error ditelan.")


"""
4. MEMBUAT CONTEXT MANAGER DENGAN @contextmanager
Cara modern: cukup buat fungsi + yield.
"""

print("\n--- @contextmanager ---")
from contextlib import contextmanager

@contextmanager
def kelola_sumber(nama):
    print(f"OPEN: membuka {nama}")
    try:
        yield f"sumber daya {nama}"
        print("PROCESS: normal selesai")
    except Exception as e:
        print(f"ERROR: {e}")
        raise
    finally:
        print("CLOSE: menutup sumber daya")

with kelola_sumber("koneksi_db") as sumber:
    print(f"Menggunakan {sumber}")

print()
with kelola_sumber("file_log") as sumber:
    print(f"Menggunakan {sumber}")
    # raise ValueError("Tiba-tiba error")   # coba aktifkan!


"""
5. CONTEXT MANAGER UNTUK WAKTU (Timing)
Bisa dipakai untuk mengukur waktu eksekusi.
"""

print("\n--- Context manager timer ---")

@contextmanager
def timer(label="Eksekusi"):
    import time
    mulai = time.time()
    try:
        yield
    finally:
        selesai = time.time()
        print(f"{label}: {(selesai - mulai):.4f} detik")

with timer("Menjumlahkan 1..1 juta"):
    total = sum(i for i in range(1_000_001))
    print(f"Total: {total}")


"""
6. MEMINDAHKAN DIREKTORI SEMENTARA (chdir)
"""

print("\n--- Context manager os.chdir ---")
import os

print("Folder awal:", os.getcwd())

@contextmanager
def pindah_folder(path):
    folder_lama = os.getcwd()
    os.chdir(path)
    try:
        yield
    finally:
        os.chdir(folder_lama)

with pindah_folder("data_output"):
    print("Sedang di:", os.getcwd())
    # Lakukan operasi di folder itu

print("Kembali ke:", os.getcwd())


"""
7. suppressed() & closing() dari contextlib
"""

print("\n--- suppressed & closing ---")
from contextlib import suppress

# suppress: menelan error tertentu tanpa try-except
with suppress(FileNotFoundError):
    with open("file_tidak_ada.txt", "r") as f:
        print(f.read())
    print("File tidak ada, tapi tidak error (ditelan).")

print("Selesai.")


"""
8. CONTOH PROGRAM: Logging Otomatis dengan Context Manager
"""

print("\n=== PROGRAM LOGGING DENGAN CONTEXT MANAGER ===")

import time

@contextmanager
def catat_aktivitas(aktivitas):
    """Mencatat waktu mulai & selesai sebuah aktivitas ke file log."""
    waktu = time.strftime("%Y-%m-%d %H:%M:%S")
    with open("data_output/aktivitas.log", "a", encoding="utf-8") as log:
        log.write(f"[{waktu}] MULAI : {aktivitas}\n")
    print(f"Mulai: {aktivitas}")
    try:
        yield
        status = "BERHASIL"
    except Exception as e:
        status = f"GAGAL ({e})"
        with open("data_output/aktivitas.log", "a", encoding="utf-8") as log:
            log.write(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] {status} : {aktivitas}\n")
        raise
    else:
        with open("data_output/aktivitas.log", "a", encoding="utf-8") as log:
            log.write(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] {status} : {aktivitas}\n")
    print("Selesai:", aktivitas)


# Demo: aktivitas pertama sukses
with catat_aktivitas("Backup database"):
    time.sleep(0.2)
    print(">>> Melakukan backup...")

# Demo aktivitas dengan error
try:
    with catat_aktivitas("Sinkronisasi data"):
        raise ConnectionError("Server tidak merespon")
except ConnectionError as e:
    print(f"Tertangkap di luar: {e}")

print("\nIsi file log:")
with open("data_output/aktivitas.log", "r", encoding="utf-8") as f:
    print(f.read())


# TUGAS LATIHAN:
# 1. Buat context manager 'koneksi' yang membuka & menutup koneksi.
# 2. Gunakan @contextmanager untuk membuat timer dengan label.
# 3. Jelaskan fungsi __enter__ dan __exit__ beserta parameternya.
