n = int(input("Enter the year:"))
if((n%4 == 0)or(n%100 != 0))and(n%400 == 0):
    print("Leap year")
else:
    print("Not leap year")
