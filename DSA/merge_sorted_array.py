# Merge Sorted Array (two pointers, filling from the BACK)
# Analogy: three detectives.
#   i = walks nums1's real numbers, right to left
#   j = walks nums2, right to left
#   k = the empty chair at the very end of nums1, where the next biggest number sits
# Why the back? The zeros (free space) are at the end, so writing there
# never overwrites a nums1 number we still need. Front-filling would.

def merge_sorted_array(nums1, nums2, m, n):
    # m and n are the REAL counts, handed in by the problem.
    # Don't use len(nums2) for i: nums1 and nums2 can have different real counts.
    i = m - 1              # last real number in nums1
    j = n - 1              # last number in nums2
    k = len(nums1) - 1     # last slot overall (same as m + n - 1)

    # Loop on j, not i. If nums2 runs out first, nums1's leftovers are
    # already in the right place, so we're done. If nums1 runs out first,
    # nums2 still has numbers to place, so we must keep going.
    while j >= 0:
        # Guard first: i < 0 means nums1 is out of real numbers.
        # Without it, nums1[-1] silently reads the LAST slot (Python
        # negative index), compares against junk, and gives a wrong answer.
        # The "or" short-circuits, so nums1[i] is never read when i < 0.
        if i < 0 or nums1[i] < nums2[j]:
            nums1[k] = nums2[j]   # nums2's number is bigger (or nums1 is dead): it takes the chair
            j -= 1
        else:
            nums1[k] = nums1[i]   # nums1's number is bigger: copy it back, don't swap
            i -= 1
        k -= 1                    # every round fills one chair, so k always steps left

    return nums1  # LeetCode returns nothing (changes nums1 in place); return is just for testing

# Time: O(m + n), each number placed once. Space: O(1), no extra list.

print(merge_sorted_array([4,5,6,0,0,0], [1,2,3], 3, 3))  # [1,2,3,4,5,6] nums1 runs out first
print(merge_sorted_array([1,2,3,0,0,0], [2,5,6], 3, 3))  # [1,2,2,3,5,6] normal case
print(merge_sorted_array([0,0,0], [1,2,3], 0, 3))        # [1,2,3] m = 0 edge case