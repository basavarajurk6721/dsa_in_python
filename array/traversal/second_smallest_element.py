def second_smallest(arr):
    smallest = float('inf')
    second = float('inf')

    for num in arr:
        if num < smallest:
            second = smallest
            smallest = num

        elif num < second and num != smallest:
            second = num

    if second == float('inf'):
        print(-1)
    else:
        print(second)


arr = [10, 25, 5, 40, 30]
second_smallest(arr)