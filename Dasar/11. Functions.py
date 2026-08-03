# ==============================================================================
# FUNCTIONS IN PYTHON (Fungsi)
# ==============================================================================
# Fungsi adalah blok kode yang bisa dipanggil berulang kali.
# Bayangkan seperti mesin: kamu memasukkan bahan (input/parameter),
# mesin memprosesnya, lalu mengeluarkan hasil (output/return).
# ==============================================================================

"""
1. MEMBUAT & MEMANGGIL FUNGSI SEDERHANA
def  = keyword untuk mendefinisikan fungsi
"""

def sapaan():
    print("Halo, selamat datang di Python!")

# Memanggil fungsi
sapaan()
sapaan()          # bisa dipanggil berulang kali


"""
2. FUNGSI DENGAN PARAMETER (Input)
Parameter adalah nilai yang dimasukkan ke dalam fungsi.
"""

def perkenalan(nama):
    print(f"Halo, nama saya {nama}.")

perkenalan("Dimas")
perkenalan("Siti")


"""
3. FUNGSI DENGAN BANYAK PARAMETER
"""

def sapa(nama, umur):
    print(f"Halo {nama}, umurmu {umur} tahun.")

# Positional argument (urutan harus sesuai)
sapa("Dimas", 20)

# Keyword argument (dengan nama, urutan bebas)
sapa(umur=21, nama="Budi")


"""
4. PARAMETER DEFAULT
Jika pemanggil tidak memberikan nilai, gunakan nilai default.
"""

def sapa2(nama, bahasa="Indonesia"):
    if bahasa == "Indonesia":
        print(f"Halo {nama}!")
    else:
        print(f"Hello {nama}!")

sapa2("Dimas")                 # pakai default bahasa = Indonesia
sapa2("Dimas", "Inggris")      # override bahasa


"""
5. RETURN VALUE (Nilai Kembalian)
Fungsi bisa mengembalikan hasil menggunakan keyword return.
"""

def tambah(a, b):
    return a + b

hasil = tambah(5, 3)
print("Hasil penjumlahan:", hasil)          # 8

# Return bisa digunakan langsung dalam ekspresi
print("Kali 2:", tambah(10, 5) * 2)         # 30


"""
6. FUNGSI DENGAN BANYAK RETURN
Fungsi bisa mengembalikan beberapa nilai sekaligus (dianggap tuple).
"""

def hitung(a, b):
    jumlah = a + b
    selisih = a - b
    kali = a * b
    return jumlah, selisih, kali

j, s, k = hitung(10, 4)
print("Jumlah:", j, "Selisih:", s, "Kali:", k)
# Output: Jumlah: 14 Selisih: 6 Kali: 40


"""
7. ARBITRARY ARGUMENTS (*args dan **kwargs)
- *args    : menerima banyak argumen posisi (jadi tuple)
- **kwargs : menerima banyak argumen keyword (jadi dictionary)
"""

def jumlahkan(*angka):
    total = 0
    for a in angka:
        total += a
    return total

print(jumlahkan(1, 2, 3))          # 6
print(jumlahkan(1, 2, 3, 4, 5))    # 15


def info(**data):
    for kunci, nilai in data.items():
        print(f"{kunci}: {nilai}")

info(nama="Dimas", umur=20, kota="Jakarta")


"""
8. SCOPE VARIABEL (Lokal & Global)
- Variabel di dalam fungsi = lokal (hanya berlaku di dalam fungsi)
- Variabel di luar fungsi  = global (bisa diakses di mana saja)
"""

nilai_global = 100          # variabel global

def ubah():
    nilai_global = 50       # ini variabel LOKAL, bukan global
    print("Di dalam fungsi:", nilai_global)   # 50

ubah()
print("Di luar fungsi:", nilai_global)        # 100 (tidak berubah)

# Untuk mengubah variabel global, gunakan keyword global
def ubah_global():
    global nilai_global
    nilai_global = 50

ubah_global()
print("Setelah global:", nilai_global)        # 50


"""
9. LAMBDA (Fungsi Anonim) - Preview singkat
Fungsi satu baris tanpa nama. Dibahas lebih lanjut di Menengah.
"""

kali = lambda x, y: x * y
print("Lambda 3 x 4:", kali(3, 4))           # 12


"""
10. CONTOH PROGRAM: Kalkulator Sederhana
"""

def kalkulator(a, b, operasi):
    if operasi == "+":
        return a + b
    elif operasi == "-":
        return a - b
    elif operasi == "*":
        return a * b
    elif operasi == "/":
        if b == 0:
            return "Error: pembagian dengan nol!"
        return a / b
    else:
        return "Operasi tidak dikenal"

print("\n--- Kalkulator Sederhana ---")
x = float(input("Angka pertama: "))
y = float(input("Angka kedua: "))
op = input("Operasi (+, -, *, /): ")
print("Hasil:", kalkulator(x, y, op))


"""
11. LATIHAN SINGKAT: Buat Fungsi
"""

# Fungsi cek genap/ganjil
def cek_genap(angka):
    return angka % 2 == 0

print("4 genap?", cek_genap(4))        # True
print("7 genap?", cek_genap(7))        # False

# Fungsi menghitung luas persegi panjang
def luas_persegi(p, l):
    return p * l

print("Luas 5x3:", luas_persegi(5, 3))  # 15
