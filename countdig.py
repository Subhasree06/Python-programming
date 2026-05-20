n = int(input("Enter N:"))
count = 0
while n > 0:
    d = n % 10
    count += 1
    n = n//10
print(count)
    
