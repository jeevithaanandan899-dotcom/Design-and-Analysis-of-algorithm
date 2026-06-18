arr=[10,20,30,45,50,60,70]
target=30
l=0
r=len(arr)-1
while  l<=r:
    mid=l+(r-l)//2
    if arr[mid]==target:
        print("Value found at index",mid)
        break
    elif arr[mid]>target:
        r=mid-1
    else:
        l=mid+1
else:
    print("Not found")