# Binary Search Implementation
# a = [1, 3, 5, 7, 9, 11]

def binary_search(arr, target):
    l, r = 0, len(arr) - 1
    while l <= r:
        mid = (l+r)//2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            l = mid + 1
        else:
            r = mid - 1
    return -1

a = [1, 3, 5, 7, 9, 11]

print(binary_search(a, 7))