arr=[1,2,4,3,5]
print("\tSelection sort")
print("\nBefore sorted:",arr)
n=len(arr)
for i in range(n-1):
    min_ind=i
    
    for j in range(i+1,n):
        if arr[j]<arr[min_ind]:
            arr[j],arr[min_ind]=arr[min_ind],arr[j]
            min_ind=j
print("\nAfter sorted:",arr)