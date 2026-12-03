def find_first_even(arr):
    found = False

    for num in arr:
        if num % 2 == 0:
            print(num)
            found = True
            break
    if not found:
        print(-1)
arr = [7, 9, 13, 20, 25, 30]
find_first_even(arr)