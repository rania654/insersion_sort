numbers = [3,5,4,1,9]

def insersion_sort(numbers, i):
    if i == len(numbers):
        return 
    sort = numbers[i]
    j = i - 1
    while j >= 0 and numbers[j] > sort:
        numbers[j+1] = numbers[j]
        j = j - 1
    numbers[j+1] = sort
    insersion_sort(numbers, i+1)





insersion_sort(numbers,1)
print(numbers)
        