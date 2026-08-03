# ==============================================================================
# DATA STRUCTURES IN PYTHON (Struktur Data)
# ==============================================================================
# Struktur data adalah cara menyimpan dan mengorganisir banyak data.
# Python punya 4 struktur data utama:
# 1. List (list)     : urutan, bisa diubah, bisa duplikat
# 2. Tuple (tuple)   : urutan, TIDAK bisa diubah, bisa duplikat
# 3. Set (set)       : tidak urut, TIDAK ada duplikat
# 4. Dictionary (dict): pasangan kunci-nilai (key-value)
# ==============================================================================

"""
============================================================
LIST - Daftar yang bisa diubah (mutable)
============================================================
"""
print("=========== LIST ===========")

# Membuat list dengan []
buah = ["apel", "mangga", "jeruk"]
print("List:", buah)

# Mengakses elemen (index mulai dari 0)
print("Elemen pertama:", buah[0])        # apel
print("Elemen terakhir:", buah[-1])      # jeruk

# Menambah elemen
buah.append("durian")       # tambah di akhir
print("Setelah append:", buah)
buah.insert(1, "pisang")    # tambah di posisi index 1
print("Setelah insert:", buah)

# Mengubah elemen
buah[0] = "anggur"
print("Setelah ubah:", buah)

# Menghapus elemen
buah.remove("mangga")       # hapus berdasarkan nilai
print("Setelah remove:", buah)
elemen_terakhir = buah.pop()   # hapus & ambil elemen terakhir
print("Pop mengembalikan:", elemen_terakhir)
print("Setelah pop:", buah)

# Operasi lain
angka = [3, 1, 4, 1, 5, 9, 2]
print("Jumlah elemen:", len(angka))
print("Nilai terbesar:", max(angka))
print("Nilai terkecil:", min(angka))
print("Jumlah total:", sum(angka))
angka.sort()
print("Setelah diurutkan:", angka)
angka.reverse()
print("Setelah dibalik:", angka)

# List bisa berisi tipe campuran
campuran = [1, "kata", 3.14, True, [1, 2]]
print("List campuran:", campuran)


"""
============================================================
TUPLE - Daftar yang TIDAK bisa diubah (immutable)
============================================================
"""
print("\n=========== TUPLE ===========")

# Membuat tuple dengan ()
koordinat = (10, 20)
print("Tuple:", koordinat)

# Akses elemen sama seperti list
print("X:", koordinat[0], "Y:", koordinat[1])

# Tuple TIDAK bisa diubah setelah dibuat
# koordinat[0] = 99  -> ERROR! TypeError

# Tuple berguna untuk data yang tidak boleh berubah
# Contoh: warna RGB, koordinat, tanggal, kunci konfigurasi
warna_rgb = (255, 0, 0)     # Merah
tanggal = (2026, 1, 15)
print("Warna merah RGB:", warna_rgb)

# Unpacking tuple (bongkar isi ke variabel)
x, y = koordinat
print("x =", x, ", y =", y)

# Tuple dengan satu elemen perlu koma
satu_elemen = (5,)
print("Satu elemen:", satu_elemen)


"""
============================================================
SET - Kumpulan tanpa duplikat (himpunan)
============================================================
"""
print("\n=========== SET ===========")

# Membuat set dengan {}
himpunan = {1, 2, 3, 3, 2, 1}
print("Set (duplikat hilang):", himpunan)   # {1, 2, 3}

# Berguna untuk menghilangkan duplikat dari list
data = [1, 2, 2, 3, 3, 3, 4]
data_unik = list(set(data))
print("Data unik:", data_unik)

# Operasi himpunan
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

print("Gabungan (union):", A | B)          # {1,2,3,4,5,6}
print("Irisan (intersection):", A & B)     # {3,4}
print("Selisih (difference):", A - B)      # {1,2}
print("Symmetric diff:", A ^ B)            # {1,2,5,6}

# Menambah dan menghapus
himpunan.add(10)
himpunan.remove(2)
print("Setelah add/remove:", himpunan)


"""
============================================================
DICTIONARY - Pasangan kunci-nilai (key-value)
============================================================
"""
print("\n=========== DICTIONARY ===========")

# Membuat dict dengan {}
siswa = {
    "nama": "Dimas",
    "umur": 20,
    "prodi": "Informatika",
    "aktif": True
}
print("Dict:", siswa)

# Mengakses nilai berdasarkan kunci
print("Nama:", siswa["nama"])
print("Umur:", siswa.get("umur"))        # .get() lebih aman

# Menambah / mengubah data
siswa["alamat"] = "Jakarta"              # tambah kunci baru
siswa["umur"] = 21                       # ubah nilai
print("Setelah update:", siswa)

# Menghapus data
del siswa["alamat"]
print("Setelah hapus:", siswa)

# Mengakses semua kunci dan nilai
print("Semua kunci:", siswa.keys())
print("Semua nilai:", siswa.values())
print("Semua pasangan:", siswa.items())

# Iterasi dict
print("\n--- Iterasi dict ---")
for key, value in siswa.items():
    print(f"{key}: {value}")

# Dict berisi list/dict (struktur kompleks)
data_sekolah = {
    "nama": "SMA Negeri 1",
    "kelas": [
        {"nama": "X IPA 1", "jumlah": 36},
        {"nama": "X IPA 2", "jumlah": 34}
    ]
}
print("\nKelas pertama:", data_sekolah["kelas"][0]["nama"])


"""
============================================================
CONTOH PROGRAM: Manajemen Daftar Belanja
============================================================
"""
print("\n=========== PROGRAM DAFTAR BELANJA ===========")

keranjang = []      # list kosong untuk menyimpan barang

while True:
    print("\n1. Tambah barang")
    print("2. Lihat keranjang")
    print("3. Keluar")
    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        nama_barang = input("Nama barang: ")
        harga = int(input("Harga: "))
        keranjang.append({"nama": nama_barang, "harga": harga})
        print(f"{nama_barang} ditambahkan!")
    elif pilihan == "2":
        if not keranjang:
            print("Keranjang masih kosong.")
        else:
            total = 0
            print("\n--- Isi Keranjang ---")
            for i, item in enumerate(keranjang, start=1):
                print(f"{i}. {item['nama']} - Rp{item['harga']:,}")
                total += item["harga"]
            print(f"Total: Rp{total:,}")
    elif pilihan == "3":
        print("Terima kasih!")
        break
    else:
        print("Pilihan tidak valid.")
