'''#Ascending order:
arr = list(map(int,input().split()))
for i in range(len(arr)):
    for j in range(0, len(arr)-i-1):
        if arr[j] > arr[j+1]:
            arr[j],arr[j+1] = arr[j+1],arr[j]
print(arr)


arr = [5, 2, 9, 1, 7]

for i in range(len(arr)):
    for j in range(0, len(arr)-i-1):
        if arr[j] > arr[j+1]:
            arr[j], arr[j+1] = arr[j+1], arr[j]

print(arr)


#Descending order:
arr = list(map(int,input().split()))
for i in range(len(arr)):
    for j in range(0, len(arr)-i-1):
        if arr[j] < arr[j+1]:
            arr[j],arr[j+1] = arr[j+1],arr[j]
print(arr)
'''

arr = list(map(int,input().split()))
for i in range(len(arr)-1,-1,-1):
    print(arr[i])
    

