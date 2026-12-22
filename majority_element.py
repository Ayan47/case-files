from collections import defaultdict
class ME:
    def majority_element(self,arr):
        length = len(arr)
        dick = defaultdict(int)
        for i in arr:
            dick[i]+=1
        for i in dick:
            if dick[i]>(length//2):
                return i

array = [[3,2,3],[2,2,1,1,1,2,2]]
m = ME()
for i in array:
    print(m.majority_element(i))