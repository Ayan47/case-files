def two_sum_sorted(arr, target):
    i = 0
    j = len(arr)-1
    while(i<j):
        if arr[i]+arr[j]>target:
            j-=1
        elif arr[i]+arr[j]<target:
            i+=1
        else:
            return [i,j]
    return []

print(two_sum_sorted([2, 7, 11, 15], 9))   # [0, 1]
print(two_sum_sorted([1, 2, 3], 100))      # []
print(two_sum_sorted([5], 10))             # []
print(two_sum_sorted([], 3))               # []