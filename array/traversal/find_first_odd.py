def find_first_odd(arr):
    found = False

    for num in arr:
        if num % 2 != 0:
            print(num)
            found = True
            break
    if not found:
        print(-1)

arr = [2,4,6,9,11,15]
find_first_odd(arr)