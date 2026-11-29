def count_even_numbers(arr):
    count = 0

    for num in arr:
        if num % 2 == 0:
            count += 1
    return count
arr = [10,15,20,25,30,35,40,45,50]
result = count_even_numbers(arr)
print(f"total even numbers is : {result}")