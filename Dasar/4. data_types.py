'''
PRIMITIVE DATA TYPES IN PYTHON

This script serves as a clean, complete guide to Python's 4 fundamental
primitive data types: Integer, Float, String, and Boolean.
Primitive types hold a single value and serve as basic building blocks.

'''

"""
UNDERSTANDING INTEGER (int) DATA TYPE

An integer is a whole number (positive, negative, or zero) without decimals.
We use integers for items that cannot be split into fractions in the real world.
"""

# ==============================================================================
# REAL-WORLD APPLICATIONS (Penerapan Integer)
# ==============================================================================

# 1. Counting Items (Menghitung Jumlah Objek)
# You cannot have 3.5 cars or 10.2 people. These must be whole numbers.
car_count = 3
total_people = 10


# 2. Age and Years (Umur dan Tahun)
# Standard database records store age and calendar years as whole integers.
user_age = 21
current_year = 2026


# 3. Game Development / Scoring (Skor Game dan Level)
# Game points, player levels, or remaining lives are tracked using integers.
player_score = 1540
player_level = 5
remaining_lives = 3


# 4. Digital Transactions / ID (ID Unik atau Jumlah Mata Uang Bulat)
# Database identification keys or exact counts of items in a shopping cart.
user_id = 908122
items_in_cart = 12


# ==============================================================================
# CODE IMPLEMENTATION & OUTPUT
# ==============================================================================

print("--- Real-World Integer Examples ---")
print("Total Cars parked:", car_count)
print("Current Year:", current_year)
print("Player Current Level:", player_level)
print("User Database ID:", user_id)
print()

# Checking the type to confirm it is an integer
print("Data Verification:")
print("Type of 'user_age':", type(user_age))  # Output: <class 'int'>



"""
UNDERSTANDING FLOAT (float) DATA TYPE

A float represents a floating-point number, which means a number with a decimal point.
We use floats for values that require precision or represent parts of a whole.
"""

# ==============================================================================
# REAL-WORLD APPLICATIONS (Penerapan Float)
# ==============================================================================

# 1. Financial Transactions & Prices (Harga dan Mata Uang)
# Used for exact pricing, taxes, discounts, or stock market values.
product_price = 19.99
tax_rate = 0.11          # 11% tax representation


# 2. Science & Measurements (Sains, Ukuran, dan Berat)
# Used when measuring physical properties that are rarely exact whole numbers.
body_temperature = 36.6  # Celsius
person_height = 1.75     # Meters
object_weight = 64.25    # Kilograms


# 3. GPS Coordinates & Geography (Titik Koordinat / GPS)
# Latitude and longitude require high decimal precision to pinpoint exact locations.
latitude = -6.2088
longitude = 106.8456     # Coordinates for Jakarta


# 4. Math Constants & Percentages (Nilai Konstanta dan Persentase)
# Used for mathematical constants or calculating ratios.
pi_value = 3.14159
download_progress = 75.8  # 75.8% completed


# ==============================================================================
# CODE IMPLEMENTATION & OUTPUT
# ==============================================================================

print("--- Real-World Float Examples ---")
print("Product Price: $", product_price)
print("Body Temperature:", body_temperature, "°C")
print("GPS Location:", latitude, ",", longitude)
print("Download Progress:", download_progress, "%")
print()

# Checking the type to confirm it is a float
print("Data Verification:")
print("Type of 'product_price':", type(product_price))  # Output: <class 'float'>


"""
UNDERSTANDING STRING (str) DATA TYPE

A string is a sequence of characters enclosed inside single quotes ('...') 
or double quotes ("..."). It is used to store text, symbols, and words.
"""

# ==============================================================================
# REAL-WORLD APPLICATIONS (Penerapan String)
# ==============================================================================

# 1. User Profiles & Identification (Informasi Profil Pengguna)
# Used to store personal names, unique IDs, or system roles.
user_fullname = "Dimas Arya Arjuna"
account_status = 'Active'


# 2. Communication & Content (Pesan dan Teks Konten)
# Used for messages, notifications, or longer paragraphs of text.
welcome_message = "Welcome back to your dashboard!"
tweet_post = "Learning Python data types today! #coding #python"


# 3. Numeric Codes That Don't Do Math (Kode Angka / Nomor Identitas)
# CRITICAL RULE: If you do not need to add or multiply a number (like a phone 
# number, zip code, or credit card), store it as a STRING, not an integer.
phone_number = "+628123456789"
postal_code = "10110"


# 4. Systems & Data Management (Alamat Email dan Direktori File)
# Used for processing network endpoints, emails, or file paths.
user_email = "dimas.arya@example.com"
file_path = "C:/Users/Documents/python_notes.txt"


# ==============================================================================
# CODE IMPLEMENTATION & OUTPUT
# ==============================================================================

print("--- Real-World String Examples ---")
print("User Fullname:", user_fullname)
print("System Message:", welcome_message)
print("Contact Phone :", phone_number)
print("Saved File At :", file_path)
print()

# Checking the type to confirm it is a string
print("Data Verification:")
print("Type of 'user_fullname':", type(user_fullname))  # Output: <class 'str'>


"""
UNDERSTANDING BOOLEAN (bool) DATA TYPE

A Boolean represents a logical state. It can only hold one of two values: 
True or False. In Python, the first letter must ALWAYS be capitalized.
"""

# ==============================================================================
# REAL-WORLD APPLICATIONS (Penerapan Boolean)
# ==============================================================================

# 1. Authentication & Security (Status Akses Pengguna)
# Used to check if a user is allowed to view private data or access a system.
is_logged_in = True
is_admin_account = False


# 2. Toggle Switches & Features (Fitur Hidup/Mati)
# Used to track user preferences or settings inside an application.
dark_mode_enabled = True
notifications_muted = False


# 3. System States & Hardware Checks (Kondisi Sistem)
# Used to monitor whether a process is running or if a component is working.
is_server_online = True
has_internet_connection = True


# 4. E-Commerce & Business Logic (Status Transaksi)
# Used to track steps in a workflow or validate item conditions.
is_item_in_stock = False
is_coupon_valid = True


# ==============================================================================
# CODE IMPLEMENTATION & OUTPUT
# ==============================================================================

print("--- Real-World Boolean Examples ---")
print("User Logged In?       :", is_logged_in)
print("Dark Mode Active?     :", dark_mode_enabled)
print("Is Server Online?     :", is_server_online)
print("Can Buy Item (In Stock?):", is_item_in_stock)
print()

# Checking the type to confirm it is a boolean
print("Data Verification:")
print("Type of 'is_logged_in':", type(is_logged_in))  # Output: <class 'bool'>