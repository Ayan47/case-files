# WHEN TO USE self.x VS A LOCAL VARIABLE (and why self is always there)
#
# Ask one question: does this data need to SURVIVE between method calls?
#
#   YES -> put it on self (usually set up in __init__).
#     Example: Stack. self.items has to keep its plates between
#     push() and pop() calls, or there is no stack at all.
#
#   NO  -> make it a plain local inside the method.
#     Example: Ransom Note and First Unique Character. The counts only
#     matter for one word. Count, answer, done. Next word needs a clean
#     slate anyway. So counts = {} inside the method, not self.dict.
#     (Ransom Note's bug was exactly this: counts on self piled up
#     across calls on the same object.)
#
# Even if I reset self.dict = {} at the top of each call, a local is
# still better: same speed, same Big O, but it tells the reader
# "scratch paper, thrown away after" instead of "this object needs to
# remember this", and nothing is left hanging on the object afterwards.
#
# Why self is still in the parameters even when I never use it:
#   s.unique(word) is secretly FirstUniqueChar.unique(s, word).
#   Python ALWAYS puts the object in the first slot, used or not.
#   Leave the slot out and it crashes with "takes 1 positional argument
#   but 2 were given". LeetCode keeps self there unused all the time.
#   (If a method truly never needs the object, @staticmethod drops self.)


class firstUniqueValue():
    def unique(self, word):
        self.dict = {}
        for w in word:
            if w not in self.dict:
                self.dict[w]=1
            else:
                self.dict[w]+=1
        for idx,val in enumerate(word):
            if self.dict[val]==1:
                return idx
        return -1

words = ["loveleetcode","leetcode","aabb"]
s = firstUniqueValue()
for word in words:
    print(s.unique(word))