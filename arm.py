n = int(input("Enter N:"))
temp = n
count = 0
while n > 0:
    d = n % 10
    count += 1
    n = n//10
strong = temp
arm = 0
while temp > 0:
    num = temp % 10
    arm = arm + (num ** count)
    temp = temp//10
if(strong==arm):
    print("Armstrong number")
else:
    print("Not a armstrong number")
