# ============================================
# Python Tuple Examples
# A tuple is an immutable ordered collection.
# Once created, its elements cannot be changed.
# Tuples can store multiple data types.
# ============================================


# Empty Tuple
empty_tuple = ()
print("Empty Tuple:", empty_tuple)


# Tuple with Strings
string_tuple = ('Geeks', 'For')
print("Tuple with Strings:", string_tuple)


# Convert List to Tuple
number_list = [1, 2, 4, 5, 6]
list_to_tuple = tuple(number_list)
print("Tuple from List:", list_to_tuple)


# Tuple from String using built-in function
string_to_tuple = tuple('Geeks')
print("Tuple from String:", string_to_tuple)


# Tuple with Mixed Data Types
mixed_tuple = (5, 'Welcome', 7, 'Geeks')
print("Mixed Tuple:", mixed_tuple)


# ============================================
# Nested Tuple
# ============================================

numbers = (0, 1, 2, 3)
languages = ('python', 'geek')
nested_tuple = (numbers, languages)

print("Nested Tuple:", nested_tuple)


# ============================================
# Tuple Repetition
# ============================================

repeat_tuple = ('Geeks',) * 3
print("Repeated Tuple:", repeat_tuple)


# ============================================
# Accessing Tuple Elements
# ============================================

char_tuple = tuple("Geeks")

# Indexing
print("First Element:", char_tuple[0])

# Slicing
print("Elements 1 to 3:", char_tuple[1:4])
print("First Three Elements:", char_tuple[:3])


# ============================================
# Tuple Unpacking
# ============================================

words = ("Geeks", "For", "Geeks")

a, b, c = words

print("Unpacked Values:")
print(a)
print(b)
print(c)


# ============================================
# Tuple Slicing Examples
# ============================================

text_tuple = tuple('GEEKSFORGEEKS')

# Remove first element
print("Without First Element:", text_tuple[1:])

# Reverse tuple
print("Reversed Tuple:", text_tuple[::-1])

# Print range of elements
print("Elements from index 4 to 8:", text_tuple[4:9])


# ============================================
# Deleting a Tuple
# ============================================

delete_tuple = (0, 1, 2, 3, 4)

del delete_tuple

# print(delete_tuple)  # This would cause an error because tuple is deleted


# ============================================
# Extended Tuple Unpacking
# ============================================

numbers_tuple = (1, 2, 3, 4, 5)

first, *middle, last = numbers_tuple

print("First:", first)
print("Middle:", middle)
print("Last:", last)