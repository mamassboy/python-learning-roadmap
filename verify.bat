@echo off
cd /d "d:/Belajar Bahasa Pemrograman/python"
echo ============================================================
echo VERIFIKASI SEMUA FILE MATERI PYTHON
echo ============================================================
echo.
set PASS=0
set FAIL=0

echo [1/12] Dasar/1. Hello_Word.py - non-interaktif
python "Dasar/1. Hello_Word.py" >nul 2>&1
if %ERRORLEVEL%==0 (echo   OK & set /a PASS+=1) else (echo   FAIL & set /a FAIL+=1)

echo [2/12] Dasar/2.print.py - non-interaktif
python "Dasar/2.print.py" >nul 2>&1
if %ERRORLEVEL%==0 (echo   OK & set /a PASS+=1) else (echo   FAIL & set /a FAIL+=1)

echo [3/12] Dasar/3. Variables.py - non-interaktif
python "Dasar/3. Variables.py" >nul 2>&1
if %ERRORLEVEL%==0 (echo   OK & set /a PASS+=1) else (echo   FAIL & set /a FAIL+=1)

echo [4/12] Dasar/4. data_types.py - non-interaktif
python "Dasar/4. data_types.py" >nul 2>&1
if %ERRORLEVEL%==0 (echo   OK & set /a PASS+=1) else (echo   FAIL & set /a FAIL+=1)

echo [5/12] Dasar/5. Operators.py - non-interaktif
python "Dasar/5. Operators.py" >nul 2>&1
if %ERRORLEVEL%==0 (echo   OK & set /a PASS+=1) else (echo   FAIL & set /a FAIL+=1)

echo [6/12] Dasar/13. Latihan_Dasar.py - non-interaktif
python "Dasar/13. Latihan_Dasar.py" >nul 2>&1
if %ERRORLEVEL%==0 (echo   OK & set /a PASS+=1) else (echo   FAIL & set /a FAIL+=1)

echo [7/12] Menengah/1. List_Dict_Comprehensions.py - non-interaktif
python "Menengah/1. List_Dict_Comprehensions.py" >nul 2>&1
if %ERRORLEVEL%==0 (echo   OK & set /a PASS+=1) else (echo   FAIL & set /a FAIL+=1)

echo [8/12] Menengah/2. Lambda_Functions.py - non-interaktif
python "Menengah/2. Lambda_Functions.py" >nul 2>&1
if %ERRORLEVEL%==0 (echo   OK & set /a PASS+=1) else (echo   FAIL & set /a FAIL+=1)

echo [9/12] Menengah/6. OOP.py - non-interaktif
python "Menengah/6. OOP.py" >nul 2>&1
if %ERRORLEVEL%==0 (echo   OK & set /a PASS+=1) else (echo   FAIL & set /a FAIL+=1)

echo [10/12] Lanjutan/2. Generators.py - non-interaktif
python "Lanjutan/2. Generators.py" >nul 2>&1
if %ERRORLEVEL%==0 (echo   OK & set /a PASS+=1) else (echo   FAIL & set /a FAIL+=1)

echo [11/12] Lanjutan/5. NumPy.py - non-interaktif
python "Lanjutan/5. NumPy.py" >nul 2>&1
if %ERRORLEVEL%==0 (echo   OK & set /a PASS+=1) else (echo   FAIL & set /a FAIL+=1)

echo [12/12] Lanjutan/6. Pandas.py - non-interaktif
python "Lanjutan/6. Pandas.py" >nul 2>&1
if %ERRORLEVEL%==0 (echo   OK & set /a PASS+=1) else (echo   FAIL & set /a FAIL+=1)

echo.
echo ============================================================
echo HASIL: %PASS% berhasil, %FAIL% gagal
echo ============================================================

