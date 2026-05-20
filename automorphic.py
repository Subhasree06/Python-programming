n = int(input("Enter N:"))
square = n * n
temp = n
while temp > 0:
    if((temp%10)!=(square%10)):
        print("Not a automorphic number")
        break
    temp = temp // 10
    square = square // 10
else:
    print("Automorphic number")
    
