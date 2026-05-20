#Simple interest:
p=int(input("Enter the principle amount:"))
r=float(input("Enter the rate of interest:"))
t=float(input("Enter the year:"))
si = (p*r*t)/100
a = p+si
print("The simple interest is :",si)
print("The total amount is:",a)

#Compound interest:
amount= p*(1+(r/100))**t
ci = amount - p
print("The compound interest is:",ci)
