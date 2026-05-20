n = int(input("Enter N:"))
for i in range(2,n+1):
    for j in range(2,i):
        if i%j == 0:
            print("Not a prime number",i)
            break
    else:
        print("Prime number",i)
