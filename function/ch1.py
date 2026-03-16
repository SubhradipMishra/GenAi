
# def sum_of_n_number(n):
#     sum = 0 
#     for i in range(1,n+1):
#         sum+=i
#     return sum




# num = input("Enter a number: ")
# num = int(num)
# sum = sum_of_n_number(num);
# print(f"The sum of 1 to {num} is : {sum}")



#*** various no of arguments using *args and **kwargs


def fun1(*args , **kwargs):
    for items in args:
        print(f"{items}")
    for key,value in kwargs.items():
        print(f"{key}:{value}")


fun1("Rohit","Virat",batsman="Surya",bowler="Bumrah")



