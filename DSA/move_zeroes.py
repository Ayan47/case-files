arr = [0,1,0,3,12]
fast = 0
slow = 0

while(fast<len(arr)):
    if arr[fast]!=0:
        arr[fast],arr[slow]=arr[slow],arr[fast]
        slow+=1
    fast+=1
print(arr)
