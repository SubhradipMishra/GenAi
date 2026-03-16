users = [
    {"id":1,"name":"Subhradip","total":100,"coupon":"A10"},
    {"id":2,"name":"Amit","total":120,"coupon":"AB1"},
    {"id":3,"name":"Soma","total":92,"coupon":"F10"}
]

discounts = {
    "A10": (0.1,0),
    "AB1": (0.2,0),
    "F10": (0,10)
}

for user in users:
    percent, fixed = discounts.get(user["coupon"], (0,0))
    
    discount_amount = user["total"] * percent + fixed
    paid_amount = user["total"] - discount_amount
    
    print(f'{user["name"]} with customer id {user["id"]} need to pay {paid_amount} rupee')