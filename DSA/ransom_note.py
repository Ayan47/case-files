# WHY self.dict PILED UP (instance attribute vs local variable)
#
# Bug I hit: I made the counts dictionary in __init__ as self.dict,
# then called s.canConstruct() three times on the SAME s.
#
# __init__ runs ONCE, when I write s = Solution().
#   Anything I hang on self (self.dict, self.items) lives on that object
#   for as long as the object exists. It is like a save file: every call
#   on s opens the same save, with whatever is already in it.
#   So test 1's letter counts were still there when test 2 ran,
#   test 2 added its letters on top, and "aa" wrongly came out True.
#
# A plain variable inside a method (counts = {}) is LOCAL.
#   It is created fresh every time the method is called,
#   and thrown away when the method returns. No leftovers.
#
# It is NOT a true global (a global lives at module level, shared by
# everything). self.x is per object: a second Solution() gets its own,
# separate self.x. But within one object, it never resets on its own.
#
# Rule of thumb:
#   Should it REMEMBER between calls?  -> put it on self (set in __init__)
#   Should it start FRESH each call?   -> make it a local inside the method
#
# Bonus: don't name a variable `dict`, it hides Python's built-in dict().


class Solution:
    def canConstruct(self, ransomNote, magazine):
        self.dict = {}
        for val in magazine:
            if val not in self.dict:
                self.dict[val]=1
            else:
                self.dict[val]+=1
        print(self.dict)
        for v in ransomNote:
            if v in self.dict:
                self.dict[v]-=1
            else:
                return False
            if self.dict[v]<0:
                return False
        return True
             



notes = ["aa","aa","holla"]
magazine = ["aab","ab","hello all"]
s = Solution()
for i in range(len(notes)):
    print(notes[i],magazine[i])
    print(s.canConstruct(notes[i],magazine[i]))