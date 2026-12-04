def sum_even_indices(arr):
    total = 0

    for i in range(len(arr)):
        if i % 2 == 0:
            total += arr[i]
    return total
arr = [10,20,30,40,50,60]
result = sum_even_indices(arr)
print("The sum of elements at even indices is:", result)