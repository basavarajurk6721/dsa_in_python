def calculate_average(arr):
    total = 0

    for num in arr:
        total += num

    avarage = total / len(arr)

    return avarage
arr = [10,20,30,40,50]
result = calculate_average(arr)
print(f"average of array element is : {result}")