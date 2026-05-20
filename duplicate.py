arr = list(map(int,input("Enter the elements:").split()))
for i in range(len(arr)):
    for j in range(i+1,len(arr)):
        if arr[i] == arr[j]:
            duplicate = arr[i]
            print(duplicate)
            break
