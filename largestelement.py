arr = list(map(int,input("Enter the elements:").split()))
largest = arr[0]

for num in arr:
    if num > largest:
        largest = num
print(largest)
