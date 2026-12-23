def concatenation_of_array(arr):
    i = 2
    newarr = []
    while i != 0:
        for num in arr:
            newarr.append(num)
        i-=1
    return newarr

main_list = [1,2,1]
print(concatenation_of_array(main_list))