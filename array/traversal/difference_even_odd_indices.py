def difference_even_odd_indices(arr):
    even_sum = 0
    odd_sum = 0

    for i in range(len(arr)):
        if i % 2 == 0:
            even_sum += arr[i]
        else:
            odd_sum += arr[i]
    difference = even_sum - odd_sum 
    print(difference)

arr = [10,20,30,40,50]
difference_even_odd_indices(arr)