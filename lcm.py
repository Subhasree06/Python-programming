a = int(input("Enter A:"))
b = int(input("Enter B:"))
if a>b:
    i = a
else:
    i = b
while i:
    if(i%a == 0)and(i%b == 0):
        print("The lcm of two numbers is ",i)
        break
    i = i+1
