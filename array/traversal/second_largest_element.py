def second_largest_element(arr):
    largest = float('-inf')
    second = float('-inf')

    for num in arr:
        if num > largest:
            second = largest
            largest = num

        elif num > second and num != largest:
            second = num
    if second == float('inf'):
        print(-1)
    else:
        print(second)
arr = [10,20,30,50,60,90,40]
second_largest_element(arr)