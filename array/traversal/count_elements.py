def count_elements(arr):
    count = 0

    for num in arr:
        count += 1

    return count
numbers = [10,20,30,40,50]
result = count_elements(numbers)
print(f" total number of elements in array : {result}")