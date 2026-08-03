# ==============================================================================
# PANDAS - Analisis Data di Python
# ==============================================================================
# Pandas adalah pustaka untuk manipulasi & analisis data tabular.
# Mirip seperti Excel di Python, tapi jauh lebih powerful.
#
# Dua struktur data utama:
# 1. Series  : kolom (1D)
# 2. DataFrame: tabel (2D) = kumpulan Series
#
# PEMASANGAN:
#   pip install pandas
# ==============================================================================

import pandas as pd


"""
1. SERIES - Data 1 Dimensi
"""

# Membuat Series dari list
s = pd.Series([10, 20, 30, 40])
print("Series:")
print(s)
print("Nilai:", s.values)
print("Index:", s.index)

# Series dengan index custom
s2 = pd.Series([85, 90, 78], index=["Dimas", "Siti", "Budi"])
print("Series dengan index:")
print(s2)
print("Nilai Dimas:", s2["Dimas"])


"""
2. DATAFRAME - Tabel 2 Dimensi
"""

# Membuat DataFrame dari dict
data = {
    "Nama": ["Dimas", "Siti", "Budi", "Ana"],
    "Umur": [20, 19, 22, 18],
    "Nilai": [85, 90, 78, 92],
    "Kota": ["Jakarta", "Bandung", "Surabaya", "Jakarta"]
}
df = pd.DataFrame(data)
print("DataFrame:")
print(df)


"""
3. MENGAKSES DATA
"""

print("--- Mengakses data ---")
print("2 baris pertama (head):")
print(df.head(2))

print("Statistik ringkas:")
print(df.describe())

print("Info dataframe:")
print(df.info())

print("Kolom 'Nilai':")
print(df["Nilai"])

print("Baris index 0-1:")
print(df.loc[0:1])       # berdasarkan label

print("Baris index 0-1 (iloc):")
print(df.iloc[0:2])      # berdasarkan posisi

print("Baris & kolom tertentu:")
print(df.loc[0, "Nama"])           # Dimas
print(df.iloc[2, 1])               # 22 (baris 2, kolom 1)


"""
4. FILTERING DATA
"""

print("--- Filtering ---")
# Nilai >= 85
print("Siswa dengan nilai >= 85:")
print(df[df["Nilai"] >= 85])

# Umur < 20 dan kota Jakarta
print("Umur < 20 dan Jakarta:")
print(df[(df["Umur"] < 20) & (df["Kota"] == "Jakarta")])

# Menggunakan .query()
print("query nilai >= 85:")
print(df.query("Nilai >= 85"))


"""
5. MENAMBAH & MENGHAPUS DATA
"""

print("--- Menambah & menghapus ---")
# Tambah kolom baru
df["Status"] = df["Nilai"].apply(lambda x: "Lulus" if x >= 75 else "Gagal")
print("Tambah kolom Status:")
print(df)

# Tambah baris baru (pakai concat, karena append() sudah dihapus di Pandas 3.x)
baris_baru = pd.DataFrame([{
    "Nama": "Rizky", "Umur": 21, "Nilai": 70,
    "Kota": "Medan", "Status": "Gagal"
}])
df = pd.concat([df, baris_baru], ignore_index=True)
print("Tambah baris:")
print(df)

# Hapus kolom
df_tanpa_status = df.drop(columns=["Status"])
print("Tanpa kolom Status:")
print(df_tanpa_status.columns)


"""
6. SORTING & GROUPBY
"""

print("--- Sorting & Grouping ---")
print("Urutkan nilai tertinggi:")
print(df.sort_values("Nilai", ascending=False))

print("Group by Kota -> rata-rata nilai:")
print(df.groupby("Kota")["Nilai"].mean())

print("Group by Kota -> count:")
print(df.groupby("Kota").size())


"""
7. MENANGANI NILAI KOSONG (NaN)
"""

print("--- Nilai kosong ---")
df_kosong = pd.DataFrame({
    "Nama": ["A", "B", "C"],
    "Nilai": [90, None, 80]
})
print(df_kosong)
print("Cek isna():")
print(df_kosong.isna())
print("Isi NaN dengan mean:")
print(df_kosong["Nilai"].fillna(df_kosong["Nilai"].mean()))


"""
8. MEMBACA & MENULIS FILE
"""

print("--- Baca & tulis file ---")

# Tulis ke CSV
df.to_csv("data_output/data_siswa.csv", index=False)
print("Disimpan ke data_siswa.csv")

# Baca dari CSV
df_baca = pd.read_csv("data_output/data_siswa.csv")
print("Dibaca kembali:")
print(df_baca)

# Tulis ke Excel (perlu openpyxl)
# df.to_excel("data_output/data_siswa.xlsx", index=False)
# df_baca = pd.read_excel("data_output/data_siswa.xlsx")


"""
9. MENGGABUNGKAN DATAFRAME (merge & concat)
"""

print("--- Merge DataFrame ---")
df1 = pd.DataFrame({"ID": [1, 2, 3], "Nama": ["A", "B", "C"]})
df2 = pd.DataFrame({"ID": [1, 2, 3], "Nilai": [80, 90, 85]})

gabung = pd.merge(df1, df2, on="ID")
print("Hasil merge:")
print(gabung)

# concat (menumpuk baris)
df_A = pd.DataFrame({"Nama": ["X"], "Nilai": [10]})
df_B = pd.DataFrame({"Nama": ["Y"], "Nilai": [20]})
tumpuk = pd.concat([df_A, df_B], ignore_index=True)
print("Hasil concat:")
print(tumpuk)


"""
10. CONTOH PROGRAM: Analisis Penjualan
"""

print("=== ANALISIS PENJUALAN ===")

# Data penjualan
penjualan = pd.DataFrame({
    "Produk": ["Apel", "Mangga", "Apel", "Jeruk", "Mangga", "Apel"],
    "Jumlah": [10, 5, 8, 12, 7, 6],
    "Harga": [5000, 15000, 5000, 8000, 15000, 5000]
})

# Tambah kolom total penjualan
penjualan["Total"] = penjualan["Jumlah"] * penjualan["Harga"]
print("Data penjualan:")
print(penjualan)

# Total pendapatan
print("Total pendapatan: Rp", penjualan["Total"].sum())

# Penjualan per produk
print("Pendapatan per produk:")
print(penjualan.groupby("Produk")["Total"].sum())

# Produk terlaris
print("Produk terlaris (jumlah):")
print(penjualan.groupby("Produk")["Jumlah"].sum().sort_values(ascending=False))


# TUGAS LATIHAN:
# 1. Buat DataFrame 10 data siswa, lalu hitung rata-rata per kelas.
# 2. Filter data dengan umur tertentu dan hitung mean.
# 3. Gabungkan dua DataFrame dengan merge dan concat.
