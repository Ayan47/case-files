def merge_alternately(str1,str2):
    minlen=min(len(str1),len(str2))
    newlist = []
    for i in range(0,minlen):
        newlist.append(str1[i])
        newlist.append(str2[i])
    newlist.append(str1[minlen:])
    newlist.append(str2[minlen:])
    return("".join(newlist))

print(merge_alternately("abc", "pqr"))   # apbqcr  (same length)
print(merge_alternately("ab", "pqrs"))   # apbqrs  (word2 longer)
print(merge_alternately("abcd", "pq"))   # apbqcd  (word1 longer)
print(merge_alternately("", "xyz"))      # xyz     (one empty)
