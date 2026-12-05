def print_both_ends(arr):
    left = 0
    right = len(arr) - 1

    while left <= right:
        print(arr[left] ,arr[right])

        left += 1
        right -= 1
arr = [10,20,30,40,50]
print_both_ends(arr)