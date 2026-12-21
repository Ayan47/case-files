def find_accomplishes(visitor_ids, target):
    finder_dict = {}
    for num in visitor_ids:
        if target - num not in finder_dict:
            finder_dict[num]=1
        else:
            return[num,target-num]

visitor_ids = [4,7,2,9]
target = 11
print(find_accomplishes(visitor_ids,target))