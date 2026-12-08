def pair_with_closest_sum(arr,target):
    left = 0
    right = len(arr) - 1

    closest_pair = None
    mid_diff = float('inf')

    while left < right:
        current_sum = arr[left] + arr[right]
        current_diff = abs(current_sum - target)

        if current_diff < mid_diff:
            mid_diff = current_diff
            closest_pair = (arr[left], arr[right])

        if current_sum < target:
            left += 1
        elif current_sum > target:
            right -= 1
        else:
            break
    return closest_pair
arr = [10, 22, 28, 29, 30, 40]

target = 54
result = pair_with_closest_sum(arr, target)
print("Closest Pair:", result)
print("Sum:", sum(result))