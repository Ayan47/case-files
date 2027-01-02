def merge(nums1,m,nums2,n):
    i = m-1
    k = len(nums1)-1
    j = n-1

    while(j>=0):
        if(i<0 or nums1[i]<nums2[j]):
            nums1[k]=nums2[j]
            j-=1
        else:
            nums1[k]=nums1[i]
            i-=1
        k-=1
    return nums1

a = [1, 2, 3, 0, 0, 0]; merge(a, 3, [2, 5, 6], 3); print(a)   # [1, 2, 2, 3, 5, 6]  (mixed)
b = [4, 5, 6, 0, 0, 0]; merge(b, 3, [1, 2, 3], 3); print(b)   # [1, 2, 3, 4, 5, 6]  (i runs out first)
c = [1];                merge(c, 1, [], 0);        print(c)   # [1]                 (nums2 empty)
d = [0];                merge(d, 0, [1], 1);       print(d)   # [1]                 (nums1 has no real numbers)
