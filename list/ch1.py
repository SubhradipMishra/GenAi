# ======================================================
#              PYTHON LIST COMPLETE DEMO
# ======================================================

print("\n================= Creating Lists =================\n")

# Using Square Brackets
a = [1, 2, 3, 4, 5]                 # List of integers
b = ['apple', 'banana', 'cherry']   # List of strings
c = [1, 'hello', 3.14, True]        # Mixed data types

print("List a:", a)
print("List b:", b)
print("List c:", c)


# Using list() Constructor
print("\nUsing list() constructor")

# d = list((1, 2, 3, 'apple', 4.5))
# print("List d:", d)

# e = list("GFG")
# print("List e:", e)


# Creating list with repeated elements
arr = [100] * 5
print("\nRepeated elements list:", arr)


# ======================================================
#              Accessing List Elements
# ======================================================

print("\n================ Accessing Elements ================\n")

nums = [100, 200, 53, 101, 443]

print("Original list:", nums)
print("First element:", nums[0])
print("From 2nd element:", nums[1:])
print("Last element:", nums[-1])
print("Elements index 1 to 3:", nums[1:4])


# ======================================================
#              Adding Elements
# ======================================================

print("\n================ Adding Elements ==================\n")

v = []

v.append(10)
print("After append(10):", v)

v.insert(0, 5)
print("After insert(0,5):", v)

v.extend([15, 20, 25])
print("After extend([15,20,25]):", v)

v.clear()
print("After clear():", v)


# ======================================================
#              Removing Elements
# ======================================================

print("\n=============== Removing Elements =================\n")

v1 = [10, 20, 30, 40, 50]

v1.remove(30)
print("After remove(30):", v1)

popped_val = v1.pop(1)
print("Popped element:", popped_val)
print("After pop(1):", v1)

del v1[0]
print("After del v1[0]:", v1)


# ======================================================
#              Nested Lists
# ======================================================

print("\n================= Nested Lists ====================\n")

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("Matrix element matrix[1][2]:", matrix[1][2])


# ======================================================
#              List Comprehension
# ======================================================

print("\n============== List Comprehension =================\n")

squares = [x**2 for x in range(1, 6)]
print("Squares from 1 to 5:", squares)


# ======================================================
#              Python List Memory Concept
# ======================================================

print("\n================ Memory Concept ===================\n")

print("Python lists store references (memory addresses)")
print("to objects rather than the actual values.")
print("Mutable objects can be modified through references.")
print("Immutable objects create new objects when modified.")

print("\n===================== END =========================\n")