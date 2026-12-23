item = ['h','e','l','l','o']
i = 0
j = len(item)-1
while(i<j and j>0 and i<len(item)-1):
    item[i],item[j] = item[j],item[i]
    i+=1
    j-=1
print(item)
