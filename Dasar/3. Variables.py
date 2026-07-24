# ==============================================================================
# VARIABLES IN PYTHON
# ==============================================================================
# A variable is a container (like a box) used to store data values.
# Python uses "Dynamic Typing", meaning you don't need to explicitly declare 
# the data type. Python automatically detects it based on the assigned value.
# ==============================================================================

# 1. Variable Assignment (Creating a Variable)
# Storing the string "Dimas Arya Arjuna" into a variable named 'name'
name = "Dimas Arya Arjuna"

# Accessing and printing the value of the variable
print(name)  # Output: Dimas Arya Arjuna


# 2. Updating a Variable (Re-assignment)
# Variables are mutable, meaning their values can be changed or updated at any time
name = "Dimas Arya Arjuna Updated"

# Accessing the updated value
print(name)  # Output: Dimas Arya Arjuna Updated


# 3. Variables with Different Data Types
# Variables can store many types of data, not just strings:

# String (Text data)
location = "Jakarta"

# Integer (Whole numbers)
age = 20

# Float (Decimal numbers)
height = 175.5

# Boolean (True or False values)
is_active = True

# List (Ordered, mutable collection of items)
hobbies = ["Reading", "Coding", "Gaming"]

# Dictionary (Key-Value pairs for structured data)
profile = {"user": "Dimas", "role": "Student"}


# 4. Checking Data Types
# You can use the type() function to verify the data type of any variable
print(location, type(location))
print(age, type(age))
print(height, type(height))
print(is_active, type(is_active))
print(hobbies, type(hobbies))
print(profile, type(profile))