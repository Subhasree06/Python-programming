n = int(input("Enter N:"))
square = n * n
sum = 0
while square > 0:
    d = square % 10
    sum = sum + d
    square = square//10
if(sum == n):
    print("Neon number")
else:
    print("Not a neon number")
    
