arr = list(map(int,input("Enter the elements:").split()))
smallest = arr[0]

for num in arr:
    if num < smallest:
        smallest = num
print(smallest)
