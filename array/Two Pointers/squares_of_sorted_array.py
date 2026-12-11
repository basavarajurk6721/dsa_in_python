def sorted_squares(arr):

    left = 0
    right = len(arr) - 1

    result = [0] * len(arr)

    position = len(arr) - 1

    while left <= right:

        left_square = arr[left] ** 2
        right_square = arr[right] ** 2

        if left_square > right_square:
            result[position] = left_square
            left += 1

        else:
            result[position] = right_square
            right -= 1

        position -= 1

    return result


arr = [-4, -1, 0, 3, 10]

result = sorted_squares(arr)

print("Squared Array:", result)