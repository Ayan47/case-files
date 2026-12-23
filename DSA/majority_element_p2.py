class ME:
    def majority_element(self, arr):
        champ = arr[0]
        count = 1
        for i in range(1,len(arr)):
            if champ==arr[i]:
                count+=1
            else:
                count-=1
            if count==-1:
                champ=arr[i]
                count=0
        return champ


array = [[3,2,3],[2,2,1,1,1,2,2]]
m = ME()
for i in array:
    print(m.majority_element(i))






# Majority Element, Boyer-Moore voting: O(n) time, O(1) space
#
# Think of it as a brawl. champ is who's in the ring, count is their health.
# - If the ring is empty (count == 0), the next number walks in as champ.
# - Same number as champ: health + 1.
# - Different number: they knock each other out, health - 1.
# When count drops to 0, nobody is champ YET. We don't pick one right then.
# The NEXT number sees count == 0 and walks in.
# The majority has more fighters than everyone else combined,
# so it is always the one left standing at the end.
#
# Trace of [3, 2, 3]:
#   3: ring empty, champ = 3, count = 1
#   2: different, count = 0  (both knocked out, ring empty)
#   3: ring empty, champ = 3, count = 1
#   answer: 3

class ME:
    def majority_element(self, arr):
        champ = None
        count = 0
        for x in arr:
            if count == 0:
                champ = x
            if x == champ:
                count += 1
            else:
                count -= 1
        return champ


tests = [[3, 2, 3], [2, 2, 1, 1, 1, 2, 2]]
m = ME()
for arr in tests:
    print(m.majority_element(arr))   # 3, then 2