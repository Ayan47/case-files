# def count_last_word_length(sentence):
#     newarr = sentence.split(" ")
#     i=-1
#     while len(newarr[i])<1:
#         i-=1
#     return (len(newarr[i]))

def count_last_word_length(sentence):
    i = -1
    count=0
    while(sentence[i]==' '):
        i=i-1
    while sentence[i]!=' ':
        count+=1
        i-=1
    return count


sentence = "The case is closed      "
print(count_last_word_length(sentence))
