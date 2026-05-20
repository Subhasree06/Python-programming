n = int(input("Enter N:"))
sum = 0
temp = n
while n > 0:
    d = n%10
    fact = 1
    for i in range(1,d+1):
        fact = fact * i
    sum = sum + fact
    n = n//10
if(temp == sum):
    print("Strong number")
else:
    print("Not a strong number")
