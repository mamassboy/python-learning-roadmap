# ==============================================================================
# PROYEK 1: KALKULATOR SEDERHANA
# ==============================================================================
# Menerapkan: operator, percabangan, fungsi, input/output, error handling
# ==============================================================================

def kalkulator():
    print("=" * 40)
    print("      KALKULATOR SEDERHANA")
    print("=" * 40)

    while True:
        print("\nOperasi yang tersedia:")
        print("  +  Penjumlahan")
        print("  -  Pengurangan")
        print("  *  Perkalian")
        print("  /  Pembagian")
        print("  q  Keluar")

        operasi = input("Pilih operasi: ").lower()
        if operasi == "q":
            print("Terima kasih! Sampai jumpa.")
            break

        if operasi not in "+-*/":
            print("Operasi tidak valid.")
            continue

        try:
            a = float(input("Angka pertama: "))
            b = float(input("Angka kedua: "))
        except ValueError:
            print("Input harus berupa angka!")
            continue

        if operasi == "+":
            hasil = a + b
        elif operasi == "-":
            hasil = a - b
        elif operasi == "*":
            hasil = a * b
        else:  # operasi == "/"
            if b == 0:
                print("Error: Tidak bisa membagi dengan nol!")
                continue
            hasil = a / b

        print(f"\nHasil: {a} {operasi} {b} = {hasil}")


if __name__ == "__main__":
    kalkulator()
