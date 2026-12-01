def find_maximum(arr):
    if len(arr) == 0:
        return None  # Return None for an empty array
    maximum = arr[0]
    for num in arr:
        if num > maximum:
            maximum = num
    return maximum
arr = [10,20,30,40,50,60]
result = find_maximum(arr)
print(f"the maximum number is : {result}")