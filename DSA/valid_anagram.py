from collections import Counter
# def analgram(word1,word2):
#     dict1 = {}
#     dict2 = {}
#     for ch in word1:
#         dict1[ch] = dict1.get(ch,0)+1
#     for ch in word2:
#             dict2[ch] = dict2.get(ch,0)+1
#     return dict1==dict2

def analgram(word1,word2):
    return Counter(word1)==Counter(word2)

word1 = "listenz"
word2 = "silent" 

print(analgram(word1,word2))