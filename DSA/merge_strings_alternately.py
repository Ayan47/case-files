def merge_string(Str1,Str2):
    newStr=[]
    minlength = min(len(Str1),len(Str2))
    for i in range(minlength):
        newStr.append(Str1[i])
        newStr.append(Str2[i])
    newStr.append(Str1[minlength:])
    newStr.append(Str2[minlength:])

    return("".join(newStr))


Str1="abc"
Str2="pqrs"
print(merge_string(Str1,Str2))