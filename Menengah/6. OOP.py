# ==============================================================================
# OBJECT-ORIENTED PROGRAMMING (OOP) IN PYTHON
# ==============================================================================
# OOP adalah paradigma pemrograman berbasis 'objek'.
# Bayangkan objek seperti mesin cetak: ada 'cetakan' (class) dan
# hasil cetakannya (object/instance).
#
# 4 pilar OOP:
# 1. Encapsulation (membungkus data + method)
# 2. Inheritance   (pewarisan sifat dari class induk)
# 3. Polymorphism  (method sama, perilaku berbeda)
# 4. Abstraction   (menyembunyikan detail kompleks)
# ==============================================================================


"""
1. MEMBUAT CLASS & OBJECT (Dasar)
class = cetakan, object = hasil cetakan
"""

print("--- Class & Object ---")

class Mobil:
    # Konstruktor: dipanggil otomatis saat object dibuat
    def __init__(self, merk, warna, tahun):
        # Atribut (data) milik object
        self.merk = merk
        self.warna = warna
        self.tahun = tahun
        self.kecepatan = 0

    # Method (perilaku) milik object
    def nyalakan(self):
        print(f"{self.merk} dinyalakan. Brummm!")

    def gas(self, tambahan):
        self.kecepatan += tambahan
        print(f"Kecepatan sekarang: {self.kecepatan} km/jam")

    def rem(self, pengurangan):
        self.kecepatan -= pengurangan
        if self.kecepatan < 0:
            self.kecepatan = 0
        print(f"Kecepatan sekarang: {self.kecepatan} km/jam")

    def info(self):
        print(f"{self.merk} ({self.warna}, {self.tahun})")


# Membuat object dari class Mobil
mobil1 = Mobil("Toyota", "Merah", 2020)
mobil2 = Mobil("Honda", "Hitam", 2022)

mobil1.info()
mobil1.nyalakan()
mobil1.gas(50)
mobil1.gas(30)
mobil1.rem(20)


"""
2. ATTRIBUTE: INSTANCE vs CLASS
- Instance attribute: data khusus tiap object
- Class attribute  : data bersama semua object
"""

print("\n--- Instance vs Class Attribute ---")

class Karyawan:
    perusahaan = "PT Maju Jaya"      # class attribute (dibagi semua)
    jumlah_karyawan = 0

    def __init__(self, nama, gaji):
        self.nama = nama             # instance attribute
        self.gaji = gaji
        Karyawan.jumlah_karyawan += 1

    def info(self):
        print(f"{self.nama} bekerja di {self.perusahaan} "
              f"dengan gaji Rp{self.gaji:,}")

k1 = Karyawan("Dimas", 5000000)
k2 = Karyawan("Siti", 6000000)

k1.info()
k2.info()
print(f"Jumlah karyawan: {Karyawan.jumlah_karyawan}")

# Mengubah class attribute (berlaku untuk semua object)
Karyawan.perusahaan = "PT Sukses Abadi"
k1.info()


"""
3. ENCAPSULATION (Pembungkusan Data)
Data 'private' ditandai dengan underscore (_) atau double underscore (__).
Akses langsung dibatasi; gunakan getter/setter atau property.
"""

print("\n--- Encapsulation ---")

class RekeningBank:
    def __init__(self, pemilik, saldo_awal):
        self.pemilik = pemilik
        self.__saldo = saldo_awal    # private (tidak bisa diakses langsung)

    # Getter
    def get_saldo(self):
        return self.__saldo

    # Setter dengan validasi
    def set_saldo(self, jumlah):
        if jumlah < 0:
            print("Saldo tidak boleh negatif!")
        else:
            self.__saldo = jumlah

    def deposit(self, jumlah):
        if jumlah > 0:
            self.__saldo += jumlah
            print(f"Deposit Rp{jumlah:,}. Saldo: Rp{self.__saldo:,}")
        else:
            print("Jumlah deposit harus positif.")

    def tarik(self, jumlah):
        if 0 < jumlah <= self.__saldo:
            self.__saldo -= jumlah
            print(f"Tarik Rp{jumlah:,}. Saldo: Rp{self.__saldo:,}")
        else:
            print("Penarikan gagal!")


rek = RekeningBank("Dimas", 1000000)
# print(rek.__saldo)  # ERROR! AttributeError
print("Saldo via getter:", rek.get_saldo())
rek.deposit(500000)
rek.tarik(200000)


"""
4. INHERITANCE (Pewarisan)
Class anak mewarisi atribut & method dari class induk.
"""

print("\n--- Inheritance ---")

class Hewan:
    def __init__(self, nama, suara):
        self.nama = nama
        self.suara = suara

    def bersuara(self):
        print(f"{self.nama} berbunyi: {self.suara}")

class Kucing(Hewan):          # Kucing mewarisi Hewan
    def __init__(self, nama):
        super().__init__(nama, "Meow")    # panggil konstruktor induk

    def mengejar_tikus(self):   # method khusus anak
        print(f"{self.nama} sedang mengejar tikus!")

class Anjing(Hewan):
    def __init__(self, nama):
        super().__init__(nama, "Guk Guk")

kucing = Kucing("Momo")
anjing = Anjing("Rex")

kucing.bersuara()             # method warisan
kucing.mengejar_tikus()       # method sendiri
anjing.bersuara()


"""
5. POLYMORPHISM (Banyak Bentuk)
Method dengan nama sama, perilaku berbeda di tiap class.
"""

print("\n--- Polymorphism ---")

class Burung(Hewan):
    def __init__(self, nama):
        super().__init__(nama, "Cuit cuit")

    def bergerak(self):
        print(f"{self.nama} terbang di udara.")

class Ikan(Hewan):
    def __init__(self, nama):
        super().__init__(nama, "Blub...")

    def bergerak(self):
        print(f"{self.nama} berenang di air.")

def tampilkan_pergerakan(hewan):
    hewan.bergerak()          # method sama, perilaku beda

tampilkan_pergerakan(Burung("Merpati"))
tampilkan_pergerakan(Ikan("Nemo"))


"""
6. PROPERTY DECORATOR (Getter/Setter Elegan)
"""

print("\n--- Property ---")

class Suhu:
    def __init__(self, celcius):
        self._celcius = celcius

    @property
    def celcius(self):
        return self._celcius

    @property
    def fahrenheit(self):
        return (self._celcius * 9 / 5) + 32

    @celcius.setter
    def celcius(self, nilai):
        if nilai < -273.15:
            print("Suhu tidak bisa di bawah nol mutlak!")
        else:
            self._celcius = nilai

s = Suhu(25)
print("Celcius:", s.celcius)
print("Fahrenheit:", s.fahrenheit)
s.celcius = 100
print("Setelah diubah:", s.celcius, "C =", s.fahrenheit, "F")


"""
7. ABSTRACT CLASS (Kelas Abstrak)
Kelas yang hanya menjadi 'template', tidak bisa dibuat objek langsung.
"""

print("\n--- Abstract Class ---")

from abc import ABC, abstractmethod

class Bentuk(ABC):
    @abstractmethod
    def luas(self):
        pass

class Persegi(Bentuk):
    def __init__(self, sisi):
        self.sisi = sisi

    def luas(self):
        return self.sisi ** 2

class Lingkaran(Bentuk):
    def __init__(self, r):
        self.r = r

    def luas(self):
        return 3.14 * self.r ** 2

# b = Bentuk()  # ERROR! Tidak bisa instansiasi abstract class

persegi = Persegi(4)
lingkaran = Lingkaran(7)
print("Luas persegi:", persegi.luas())
print("Luas lingkaran:", lingkaran.luas())


"""
8. MAGIC METHODS (dunder methods)
Method spesial yang diawali & diakhiri underscore ganda (__).
Contoh: __init__, __str__, __repr__, __len__, __add__, __eq__.
"""

print("\n--- Magic Methods ---")

class Buku:
    def __init__(self, judul, halaman):
        self.judul = judul
        self.halaman = halaman

    def __str__(self):          # representasi untuk user
        return f"Buku: {self.judul} ({self.halaman} halaman)"

    def __repr__(self):         # representasi untuk developer
        return f"Buku('{self.judul}', {self.halaman})"

    def __len__(self):          # dipakai oleh len()
        return self.halaman

    def __add__(self, other):   # dipakai oleh +
        return self.halaman + other.halaman

b1 = Buku("Python Dasar", 300)
b2 = Buku("Python Lanjutan", 450)

print(str(b1))
print(repr(b1))
print("Panjang (halaman):", len(b1))
print("Total halaman:", b1 + b2)


"""
9. CONTOH PROGRAM: Sistem Manajemen Perpustakaan
"""

print("\n=== PROGRAM PERPUSTAKAAN ===")

class Perpustakaan:
    def __init__(self, nama):
        self.nama = nama
        self.daftar_buku = []

    def tambah_buku(self, buku):
        self.daftar_buku.append(buku)
        print(f"Buku '{buku.judul}' ditambahkan.")

    def tampilkan_buku(self):
        if not self.daftar_buku:
            print("Perpustakaan kosong.")
        else:
            print(f"\n--- Perpustakaan: {self.nama} ---")
            for i, buku in enumerate(self.daftar_buku, start=1):
                print(f"{i}. {buku}")

    def cari_judul(self, kata):
        hasil = [b for b in self.daftar_buku if kata.lower() in b.judul.lower()]
        if hasil:
            print("Hasil pencarian:")
            for b in hasil:
                print("-", b)
        else:
            print("Tidak ditemukan.")

pustaka = Perpustakaan("Pustaka Nusantara")
pustaka.tambah_buku(Buku("Pemrograman Python", 350))
pustaka.tambah_buku(Buku("Data Science", 420))
pustaka.tambah_buku(Buku("Machine Learning", 500))
pustaka.tampilkan_buku()
pustaka.cari_judul("python")


# TUGAS LATIHAN:
# 1. Buat class 'Mahasiswa' dengan atribut nama, nim, ipk dan method info().
# 2. Buat class 'Manajer' yang mewarisi 'Karyawan' dengan atribut tunjangan.
# 3. Implementasikan encapsulation pada class 'Akun' dengan property getter/setter.
