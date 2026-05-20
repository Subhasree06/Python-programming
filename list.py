'''n = int(input("Enter the number of list items to be entered:"))
arr = []
for i in range(n):
    nums = int(input("Enter element:"))
    arr.append(nums)
print(arr)
'''

'''
arr = [1,2,3,4,5,6]
print(arr)
'''

arr = list(map(int,input("Enter the elements:").split()))
print(arr)

