
def infinite_orders():
    count = 1 
    while True:
        yield f"Refill Plate for {count} times."
        count+=1


orders = infinite_orders()
for i in range(1,6):
 print(next(orders))