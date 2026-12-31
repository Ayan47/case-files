def subsequence(s,t):
    i=0
    j=0
    while(i<len(t) and j<len(s)):
        if t[i]==s[j]:
            j+=1
        i+=1
    return j==len(s)


print(subsequence("ace","abcde"))
print(subsequence("aec","abcde"))
print(subsequence("","abc"))
print(subsequence("abc",""))