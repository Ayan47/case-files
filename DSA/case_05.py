def count_evens(numbers):
    counter_strike = 0
    for num in numbers:
        if num%2==0:
            counter_strike+=1
    return counter_strike


numbers = [4,7,2,7,9]
print(count_evens(numbers))