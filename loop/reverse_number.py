num = input("Enter a number: ")
num = int(num)

newNum = 0
while(num!=0):
    ld = num%10
    newNum = newNum*10 + ld 
    num = num // 10 
print(f"The reverse of new number is: {newNum} ");