# ==============================================================================
# DECORATORS IN PYTHON (Dekorator)
# ==============================================================================
# Decorator adalah fungsi yang 'membungkus' fungsi lain untuk menambah
# perilaku tanpa mengubah kode aslinya.
# Bayangkan seperti stiker yang ditempel di kotak: isi kotak tetap sama,
# tapi sekarang kotaknya tampak lebih menarik.
# ==============================================================================


"""
1. FUNGSI ADALAH OBJEK (Dasar yang harus dipahami)
Di Python, fungsi bisa disimpan di variabel, dikirim ke fungsi lain,
dan dikembalikan dari fungsi.
"""

def sapa(nama):
    return f"Halo, {nama}!"

# Fungsi disimpan ke variabel
salam = sapa
print(salam("Dimas"))          # Halo, Dimas!

# Fungsi dikirim sebagai argumen
def teriak(fungsi, nama):
    hasil = fungsi(nama)
    return hasil.upper()

print(teriak(sapa, "Siti"))    # HALO, SITI!


"""
2. FUNGSI DI DALAM FUNGSI (Inner Function)
"""

def pembungkus(pesan):
    def dalam():
        return f"[{pesan}]"
    return dalam

b = pembungkus("Halo dunia")
print(b())                     # [Halo dunia]


"""
3. MEMBUAT DECORATOR SEDERHANA
Decorator = fungsi yang menerima fungsi dan mengembalikan fungsi baru.
"""

print("\n--- Decorator Sederhana ---")

def dekor_tegaskan(fungsi):
    def pembungkus(*args, **kwargs):
        print("=" * 30)
        hasil = fungsi(*args, **kwargs)
        print("=" * 30)
        return hasil
    return pembungkus

@dekor_tegaskan
def sapa_nama(nama):
    return f"Halo, {nama}!"

print(sapa_nama("Dimas"))


"""
4. DECORATOR UNTUK MENGUKUR WAKTU EKSEKUSI
Contoh penggunaan dekorator yang berguna di dunia nyata.
"""

print("\n--- Decorator Timer ---")
import time

def timer(fungsi):
    def pembungkus(*args, **kwargs):
        mulai = time.time()
        hasil = fungsi(*args, **kwargs)
        selesai = time.time()
        print(f"  (Waktu eksekusi {fungsi.__name__}: "
              f"{(selesai - mulai):.4f} detik)")
        return hasil
    return pembungkus

@timer
def hitung_total(n):
    total = 0
    for i in range(n):
        total += i ** 2
    return total

print("Hasil:", hitung_total(5_000_000))


"""
5. DECORATOR DENGAN ARGUMEN
Decorator berparameter = dekorator di dalam dekorator.
"""

print("\n--- Decorator dengan Argumen ---")

def ulangi(n_kali):
    def dekorator(fungsi):
        def pembungkus(*args, **kwargs):
            for _ in range(n_kali):
                fungsi(*args, **kwargs)
        return pembungkus
    return dekorator

@ulangi(3)
def cetak_pesan(pesan):
    print(pesan)

cetak_pesan("Dekorator dipanggil!")


"""
6. DECORATOR BAWAAN PYTHON
"""

# @classmethod, @staticmethod, @property adalah decorator bawaan
print("\n--- Decorator Bawaan ---")

class Matematika:
    nilai_pi = 3.14159

    @classmethod
    def lingkaran(cls, r):          # menerima class, bukan instance
        return cls.nilai_pi * r ** 2

    @staticmethod
    def tambah(a, b):               # tidak menerima self/class
        return a + b

print("Luas (classmethod):", Matematika.lingkaran(7))
print("Tambah (staticmethod):", Matematika.tambah(2, 3))


"""
7. FUNCTOOLS.WRAPS
Digunakan agar nama & dokumentasi fungsi asli tetap terjaga.
"""

print("\n--- functools.wraps ---")
from functools import wraps

def dekor_log(fungsi):
    @wraps(fungsi)                          # menjaga metadata fungsi
    def pembungkus(*args, **kwargs):
        print(f"Memanggil {fungsi.__name__}...")
        return fungsi(*args, **kwargs)
    return pembungkus

@dekor_log
def kalikan(a, b):
    """Mengalikan dua angka."""
    return a * b

print(kalikan(4, 5))
print("Nama fungsi:", kalikan.__name__)     # 'kalikan' (bukan 'pembungkus')
print("Dokumentasi:", kalikan.__doc__.strip())


"""
8. CONTOH PROGRAM: Sistem Login dengan Decorator
"""

print("\n=== SISTEM LOGIN DENGAN DECORATOR ===")

pengguna_login = {"username": None}

def butuh_login(fungsi):
    @wraps(fungsi)
    def pembungkus(*args, **kwargs):
        if pengguna_login["username"] is None:
            print("Akses ditolak! Silakan login dulu.")
            return None
        return fungsi(*args, **kwargs)
    return pembungkus

def login(username):
    pengguna_login["username"] = username
    print(f"Login berhasil! Selamat datang, {username}.")

@butuh_login
def lihat_profil():
    username = pengguna_login["username"]
    print(f"Profil pengguna: {username}")

@butuh_login
def upload_foto():
    print("Foto berhasil diunggah.")

# Coba akses tanpa login
lihat_profil()          # Akses ditolak!

# Login lalu akses
login("dimas")
lihat_profil()
upload_foto()


# TUGAS LATIHAN:
# 1. Buat decorator 'waktu_eksekusi' untuk mengukur berapa lama sebuah fungsi jalan.
# 2. Buat decorator 'butuh_admin' yang hanya mengizinkan user dengan role admin.
# 3. Gunakan functools.wraps pada dekorator buatanmu.
