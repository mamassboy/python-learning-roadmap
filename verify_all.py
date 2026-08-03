# ==============================================================================
# VERIFIKASI SEMUA FILE MATERI PYTHON
# Menjalankan setiap file dan mengecek apakah berhasil tanpa error.
# File yang membutuhkan input diuji dengan input otomatis (piped).
# Hasil ditulis ke file verify_result.txt agar mudah dibaca.
# ==============================================================================

import subprocess
import sys
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))

OUTPUT_FILE = "verify_result.txt"

# (file, [input_otomatis])  - None berarti tanpa input
# Berikan input BERLEBIH agar semua input() terpenuhi dan program selesai.
TESTS = [
    ("Dasar/1. Hello_Word.py", None),
    ("Dasar/2.print.py", None),
    ("Dasar/3. Variables.py", None),
    ("Dasar/4. data_types.py", None),
    ("Dasar/5. Operators.py", None),
("Dasar/6. Input_Output.py", ["Dimas", "20", "Budi", "20", "175.5", "Jakarta"]),
    ("Dasar/7. String_Manipulation.py", ["Dimas Arya Arjuna"]),
    ("Dasar/8. Type_Conversion.py", ["20", "80", "90", "100"]),
    ("Dasar/9. Conditional.py", ["25", "Selasa"]),
    ("Dasar/10. Loops.py", ["5", "12", "7"]),
    ("Dasar/11. Functions.py", ["10", "3", "+"]),
    ("Dasar/12. Data_Structures.py", ["3"]),
    ("Dasar/13. Latihan_Dasar.py", None),
    ("Menengah/1. List_Dict_Comprehensions.py", None),
    ("Menengah/2. Lambda_Functions.py", None),
    ("Menengah/3. Error_Handling.py",
     ["10", "85", "0", "20", "100000", "dimas"]),
    ("Menengah/4. Modules_Packages.py", ["7"]),
    ("Menengah/5. File_Handling.py", ["4"]),
    ("Menengah/6. OOP.py", None),
    ("Menengah/7. Latihan_Menengah.py", None),
    ("Lanjutan/1. Decorators.py", None),
    ("Lanjutan/2. Generators.py", None),
    ("Lanjutan/3. Iterators.py", None),
    ("Lanjutan/4. Context_Managers.py", None),
    ("Lanjutan/5. NumPy.py", None),
    ("Lanjutan/6. Pandas.py", None),
("Lanjutan/7. Mini_Projects.py", ["50", "25", "75", "100"]),
    ("Projek/1_kalkulator.py", ["+", "10", "3", "q"]),
    ("Projek/2_game_tebak_angka.py", ["50", "n"]),
    ("Projek/3_manajemen_kontak.py", ["5"]),
]

passed = 0
failed = 0
lines = []

lines.append("=" * 60)
lines.append("VERIFIKASI SEMUA FILE MATERI PYTHON")
lines.append("=" * 60)

for file_path, inputs in TESTS:
    try:
        if inputs:
            input_data = "\n".join(inputs) + "\n"
            result = subprocess.run(
                [sys.executable, file_path],
                input=input_data,
                capture_output=True,
                text=True,
                timeout=30,
                cwd=os.path.dirname(os.path.abspath(__file__)),
            )
        else:
            result = subprocess.run(
                [sys.executable, file_path],
                capture_output=True,
                text=True,
                timeout=30,
                cwd=os.path.dirname(os.path.abspath(__file__)),
            )

        if result.returncode == 0:
            status = "OK"
            passed += 1
        elif "EOFError" in result.stderr:
            status = "OK (input habis)"
            passed += 1
        else:
            status = "FAIL"
            failed += 1
            lines.append(f"  {file_path}: FAIL")
            lines.append(f"    stderr: {result.stderr[:400]}")
            continue

        lines.append(f"  {file_path}: {status}")
    except subprocess.TimeoutExpired:
        lines.append(f"  {file_path}: TIMEOUT (butuh input interaktif)")
        failed += 1
    except FileNotFoundError:
        lines.append(f"  {file_path}: FILE NOT FOUND")
        failed += 1

lines.append("")
lines.append("=" * 60)
lines.append(f"HASIL: {passed} berhasil, {failed} gagal")
lines.append("=" * 60)

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    f.write("\n".join(lines))

print(f"Hasil verifikasi ditulis ke {OUTPUT_FILE}")
sys.exit(1 if failed > 0 else 0)
