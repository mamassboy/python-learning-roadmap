# ==============================================================================
# STRING MANIPULATION IN PYTHON (Manipulasi String)
# ==============================================================================
# String adalah teks. Di Python, string bisa dimanipulasi dengan berbagai cara:
# slicing, method bawaan, penggabungan, dan pengulangan.
# ==============================================================================

"""
1. STRING BASICS (Dasar String)
"""

# String bisa ditulis dengan kutip tunggal atau ganda
nama1 = 'Dimas'
nama2 = "Arjuna"

# String multi-baris dengan triple quote
teks = """Ini adalah teks
yang terdiri dari
beberapa baris."""
print(teks)


"""
2. STRING CONCATENATION & REPETITION (Gabung & Ulang String)
"""

# Penggabungan dengan operator +
nama_depan = "Dimas"
nama_belakang = "Arjuna"
nama_lengkap = nama_depan + " " + nama_belakang
print(nama_lengkap)          # Dimas Arjuna

# Pengulangan dengan operator *
print("Hai " * 3)            # Hai Hai Hai
print("-" * 30)              # Membuat garis pemisah


"""
3. INDEXING & SLICING (Mengakses Karakter & Potongan String)
"""

kata = "PYTHON"

# Indexing: setiap karakter punya nomor posisi (index), dimulai dari 0
print("Karakter pertama :", kata[0])    # P
print("Karakter kedua   :", kata[1])    # Y
print("Karakter terakhir:", kata[-1])   # N  (index negatif dari belakang)

# Slicing: mengambil potongan string  [start:stop:step]
# CATATAN: stop TIDAK ikut diambil (exclusive)
print(kata[0:3])    # PYT  (index 0,1,2)
print(kata[2:])     # THON (dari index 2 sampai akhir)
print(kata[:4])     # PYTH (dari awal sampai index 3)
print(kata[::2])    # PTO  (lompat 2 langkah)
print(kata[::-1])   # NOHTY P (membalik string)


"""
4. STRING METHODS (Method Bawaan String)
Method adalah fungsi khusus yang 'menempel' pada objek string.
"""

kalimat = "  belajar Python itu Menyenangkan  "

print("1. len():", len(kalimat))                     # panjang karakter
print("2. lower():", kalimat.lower())                # huruf kecil semua
print("3. upper():", kalimat.upper())                # huruf besar semua
print("4. title():", kalimat.title())                # awal kata kapital
print("5. capitalize():", kalimat.capitalize())      # awal kalimat kapital
print("6. strip():", kalimat.strip())                # hapus spasi di awal/akhir
print("7. lstrip():", kalimat.lstrip())              # hapus spasi di kiri
print("8. rstrip():", kalimat.rstrip())              # hapus spasi di kanan
print("9. replace():", kalimat.replace("Python", "Coding"))
print("10. split():", kalimat.strip().split())       # pecah jadi list kata
print("11. join():", "-".join(["a", "b", "c"]))      # gabung list jadi string
print("12. count():", kalimat.lower().count("a"))    # hitung kemunculan 'a'
print("13. find():", kalimat.find("Python"))         # posisi kata 'Python'
print("14. startswith():", kalimat.strip().startswith("belajar"))  # True
print("15. endswith():", kalimat.strip().endswith("Menyenangkan")) # True


"""
5. STRING VALIDATION METHODS (Method Pengecekan String)
"""

angka_teks = "12345"
huruf_teks = "abc"
campuran = "abc123"

print(angka_teks.isdigit())    # True  (semua angka)
print(huruf_teks.isalpha())    # True  (semua huruf)
print(campuran.isalnum())      # True  (huruf dan/atau angka)
print("   ".isspace())         # True  (semua spasi)
print("Hello".isupper())       # False
print("HELLO".isupper())       # True


"""
6. CONTOH PROGRAM: Memproses Nama Pengguna
"""

print("\n=== PROGRAM CEK NAMA PENGGUNA ===")
nama_input = input("Masukkan nama lengkap: ")

# Bersihkan spasi dan ubah ke format judul
nama_bersih = nama_input.strip().title()
print(f"Nama setelah diproses: {nama_bersih}")

# Cek panjang nama
print(f"Jumlah huruf: {len(nama_bersih.replace(' ', ''))}")

# Sapaan berdasarkan inisial
inisial = nama_bersih.split()
if len(inisial) >= 2:
    singkatan = inisial[0][0] + inisial[1][0]
    print(f"Inisial kamu: {singkatan}")
else:
    print("Inisial kamu:", inisial[0][0])

