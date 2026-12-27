def move_zeros(arr):
    i=0
    j=0

    if len(arr)<1:
        return None
    if len(arr)<2:
        return arr
    while(j<len(arr)):
        if arr[j]!=0:
            arr[i],arr[j]=arr[j],arr[i]
            i+=1
        j+=1
    return arr

newarr = [0,1,0,3,12]
print(move_zeros(newarr))