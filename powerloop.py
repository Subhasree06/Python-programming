base = int(input("Enter base value:"))
power = int(input("Enter the power value:"))
result = 1
for i in range(1,power+1):
    result = result * base
print("The value of",base,"^",power,"is",result)
    
