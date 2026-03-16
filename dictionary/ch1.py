

# creating dictionary
menu = {
    1:"Salad",
    2:"Mixed Fried Rice",
    3:"Chili Chicken"
}


# creating dictionary using dict() conststructor

d1 = dict(a = "Subhradip",b = "Puja" )


#** Accessing Dictionary Items

# Using key
print(menu[1])

# Using get
print(menu.get(2))

#*** Adding and Updating Dictionary Items

# Adding new Elment
menu[4] = "Ice Cream"
# Update the existing value
menu[3] = "Mutton Curry"

print(menu.items())


#** Removing Dictionary Items

# del: removes an item using its key

del menu[4]

print(menu.items())


# Using pop() 
val = d1.pop("b")
print(val)


# using popitem()


key, val = d1.popitem()
print(f"Key: {key}, Value: {val}")



d2 = {
    "name":"Subhradip",
    "email":"mishrasubhradip2005@gmail.com"
}

print(d2)

# Using clear()
d2.clear()
print(d2)


#*** Iterating Through a Dictionary

details = {
    "name":"Subhradip Mishra",
    "email":"mishrasubhradip2005@gmail.com",
    "mobile":"9732594577",
    "address":"WestBengal"
}

# Iterate over keys
for key in details:
    print(key)

print(""
""
""
"")

# Iterate over values
for value in details.values():
    print(value)

print(""
""
""
""
"")

# Iterate over key-value pairs
for key, value in details.items():
    print(f"{key}: {value}")

print("" \
"" \
"" \
"" \
"")