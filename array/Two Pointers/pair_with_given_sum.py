def find_pair(arr,target):
    left = 0
    right = len(arr)-1

    while left < right:
        total = arr[left] + arr[right]

        if total == target:
            print(arr[left], arr[right])
            return

        elif total < target:
            left += 1
        else:
            right -= 1
    print("Pair not fond")

arr = [1,2,4,6,8,9]
target = 10
result = find_pair(arr,target)