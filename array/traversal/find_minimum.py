def find_minimum(arr):
    if len(arr) == 0:
        return None
    
    minimum = arr[0]
    for num in arr:
        if num < minimum:
            minimum = num
    return minimum

arr = [10, 50, 20, 80, 30, 5, 60]

result = find_minimum(arr)
print("Minimum element:", result)