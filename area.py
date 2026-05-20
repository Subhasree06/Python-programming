#circle:
r = int(input("Enter the radius:"))
print("The area of circle is:",(3.14*r*r))
print("The circumference of circle is:",(2*3.14*r))

#rectangle:
l = int(input("Enter the length:"))
b = int(input("Enter the breadth:"))
print("The perimeter of rectangle is:",(2*(l+b)))
print("The area of rectangle is:",(l*b))
print("The diagonal of rectangle is:",((l**2)+(b**2))**0.5)

#triangle:
base = int(input("Enter the base:"))
height = int(input("Enter the height:"))
print("The area of triangle is:",((1/2)*base*height))
a = int(input("Enter a:"))
b = int(input("Enter b:"))
c = int(input("Enter c:"))
side = (a+b+c)/2
area_tri = (side*(side-a)*(side-b)*(side-c))**0.5
print("The area of triangle with herons is:",area_tri)

#square:
a = int(input("Enter the side:"))
print("The area of square is:",a*a)
print("The perimeter of square is:",4*a)
print("The diagonal of square is:",a*(2**0.5))
