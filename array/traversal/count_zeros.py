def count_zeros(arr):
    count = 0 
    for num in arr:
        if num == 0:
            count += 1
    return count 
arr = [0, 1, 2, 0, 3, 0, 4, 5]
result = count_zeros(arr)
print(f"total zeros is : {result}")