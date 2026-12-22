arr=[1,2,3,4,5]
n=len(arr)
print(n)
for i in range(n-1):
    print(f"this is i {i}")
    for j in range(n-1-i):
       print(f"this is j {j}")
       print(f"This is n-1-i {n-1-i}")
       if arr[j]>arr[j+1]:
           arr[j],arr[j+1]=arr[j+1],arr[j]

print(arr)
