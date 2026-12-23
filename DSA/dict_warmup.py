def dict_measuring_contest(word, target):
    dicktator = {}
    for i in word:
        if i not in dicktator:
            dicktator[i]=1
        else:
            dicktator[i]+=1

    return [dicktator, target in dicktator]

word = "dictionary"
target = "z"
print(dict_measuring_contest(word,target))
