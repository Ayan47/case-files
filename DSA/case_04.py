def max_value(numbers):
    if len(numbers)<1:
        return None
    max_payne = numbers[0]
    for number in numbers[1:]:
        if number>max_payne:
            max_payne=number
    return max_payne

numbers = [4,7,2,7,9]
print(max_value(numbers))