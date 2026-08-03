# ==============================================================================
# PROYEK 2: GAME TEBAK ANGKA
# ==============================================================================
# Menerapkan: loop, random, percabangan, error handling, fungsi
# ==============================================================================

import random


def game_tebak_angka():
    print("=" * 40)
    print("      GAME TEBAK ANGKA")
    print("=" * 40)
    print("Saya memikirkan angka 1-100.")
    print("Coba tebak! Kamu punya 10 kesempatan.")

    angka_rahasia = random.randint(1, 100)
    batas_percobaan = 10

    for percobaan in range(1, batas_percobaan + 1):
        print(f"\nKesempatan ke-{percobaan}/{batas_percobaan}")

        try:
            tebakan = int(input("Tebakan kamu: "))
        except ValueError:
            print("Masukkan angka yang valid!")
            continue

        if tebakan < 1 or tebakan > 100:
            print("Angka harus antara 1-100!")
            continue

        if tebakan < angka_rahasia:
            print("Terlalu kecil! Naikkan tebakanmu.")
        elif tebakan > angka_rahasia:
            print("Terlalu besar! Turunkan tebakanmu.")
        else:
            print(f"\nBENAR! Angkanya {angka_rahasia}.")
            print(f"Kamu berhasil dalam {percobaan} percobaan.")
            return

    print(f"\nKesempatan habis. Angka rahasianya adalah {angka_rahasia}.")


def main():
    # Loop untuk main lagi
    while True:
        game_tebak_angka()
        main_lagi = input("\nMain lagi? (y/n): ").lower()
        if main_lagi != "y":
            print("Terima kasih sudah bermain!")
            break


if __name__ == "__main__":
    main()
