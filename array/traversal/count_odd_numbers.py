def count_odd_numbers(arr):
    count = 0

    for num in arr:
        if num % 2 != 0:
            count += 1
    return count
arr = [10, 15, 20, 25, 30, 35, 40]
result = count_odd_numbers(arr)
print(f"total odd numbers is : {result}")