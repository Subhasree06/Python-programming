n = int(input("Enter N:"))
dig = int(input("Enter the digit to find its frequency:"))
count = 0
while n > 0:
    d = n % 10
    if d == dig:
       count = count + 1
    n = n//10
print("The frequency of ",dig, "is ",count)
