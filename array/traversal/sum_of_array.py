def sum_of_array(arr):
    total = 0

    for num in arr:
        total+=num
    return total
arr = [10, 20, 30, 40, 50]
result = sum_of_array(arr)
print(f"sum of the arr elements is : {result}")