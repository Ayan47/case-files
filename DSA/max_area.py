def max_area(arr):
    maxval = 0
    i = 0
    j = len(arr)-1

    while(i<j):
        if (arr[i]<arr[j]):
            if maxval<arr[i]*(j-i):
                maxval=arr[i]*(j-i)
            i+=1
        elif (arr[i]>arr[j]):
            if maxval<arr[j]*(j-i):
                maxval=arr[j]*(j-i)
            j-=1
        else:
            if maxval<arr[j]*(j-i):
                maxval=arr[j]*(j-i)
            j-=1
    return maxval

print(max_area([1,8,6,2,5,4,8,3,7]))
