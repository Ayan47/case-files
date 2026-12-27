def remove_duplicates(arr):
    if len(arr)<1:
        return 0
    if len(arr)<2:
        return 1
    i=0
    j=i+1

    while(j<len(arr)):
        if arr[i]!=arr[j]:
            i+=1
            arr[i]=arr[j]
        j+=1
    return i+1


print(remove_duplicates([1,1,2,2,3]))