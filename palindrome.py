def sort_desc(arr):
    n =len(arr)
    for i in range(n):
        for j in range (0, n-i-1):
            if arr[j]<arr[j+1]:
                arr[j],arr[j+1]= arr[j+1],arr[j]
    return arr

arr =[1,12,13,141,156,177,122]
print("original array", arr)

print("sorted in descending order:",sort_desc(arr))

            
