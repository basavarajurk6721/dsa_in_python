def check_array_palindrome(arr):
    left = 0
    right = len(arr)-1

    while left < right:
        if arr[left] != arr[right]:
            print("not polindrome")
            return
        left += 1
        right -= 1
    print("polindrome")
arr = [10,20,30,20,10]
check_array_palindrome(arr)