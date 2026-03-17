

def starter_menu():
    yield "Salad"
    yield "Fish Fry"

def men_course_menu():
    yield "Mixed Fried Rice"
    yield "Chili Chicken"

def full_menu():
    yield from starter_menu()
    yield from men_course_menu()

for menu in full_menu():
    print(menu)
 
fullMenu  = full_menu()
fullMenu.close() 