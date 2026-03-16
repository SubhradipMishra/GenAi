
n = input ("Enter a number: ")
n = int(n) ;
total = 0
while(n!=0):
    total += n%10;
    n//=10
print(f"The sum of all digits of given number is: {total}")