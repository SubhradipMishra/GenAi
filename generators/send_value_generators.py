
def chai_customer():
    print("Welcome to Chai Shop!, What chai would you like to have?")
    order = yield
    while True:
        print(f"Preparing {order} chai")
        order = yield 


teaStall = chai_customer()
next(teaStall)
teaStall.send("Masala")
teaStall.send("Elaichi")
   fggg\gteds,f,f