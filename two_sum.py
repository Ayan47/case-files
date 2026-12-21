def two_sum(number,target):
    dick = {}
    for i in range(len(number)):
        if target-number[i] not in dick:
            dick[number[i]]=i
        else:
            return [dick[target-number[i]],i]


number = [2,7,11,15]
target = 9
print(two_sum(number,target))