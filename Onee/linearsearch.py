arr=[5,10,15,20]
val=15
for i in range(len(arr)):
    if arr[i]==val:
        print("value found at:",i)
        break
else:
    print("Not found")    
