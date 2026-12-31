def pivot_index(nums):
    total=0
    for i in nums:
        total+=i

    left = 0
    for i in range(len(nums)):
        if total-(left+nums[i])==left:
            return i
        else:
            left+=nums[i]
    return -1


print(pivot_index([1,7,3,6,5,6]))
print(pivot_index([1,2,3]))
print(pivot_index([2,1,-1]))