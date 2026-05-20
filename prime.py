n = int(input("Enter N:"))
prime = 0
for i in range(2,n):
    if(n % i == 0):
        prime += 1
if(prime==0):
    print("Prime number")
else:
    print("Not a prime number")
