def move_zeros(arr):
    i = 0

    for j in range(len(arr)):
        if arr[j] != 0:
            arr[i], arr[j] = arr[j], arr[i]
            i += 1

    return arr


arr = [0, 1, 0, 3, 12]

result = move_zeros(arr)

print("Array after moving zeros:", result)