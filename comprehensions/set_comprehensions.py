ResturentsMenu = {
   "DadaBoudi":["Mutton Biryani","Chicken Curry"],
   "DBapi":["Chicken Biryani","Chicken Curry"],
   "Arselan":["Chicken Biryani","Mutton Kosha"]
}

all_items = {item for menu in ResturentsMenu.values() for item in menu}

# specialMenu = list(set(all_items))

print(all_items)