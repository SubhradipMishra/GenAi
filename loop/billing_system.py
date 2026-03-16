
names = ["Subhra","Sam","Rohit","Puja"]
bills = [50,70,45,100]



for name,amount in zip(names,bills):
    print(f"{name} paid -> {amount}/-")