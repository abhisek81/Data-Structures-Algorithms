def binary_search(arr, target):
    left, right = 0, len(arr) - 1

    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1

# Example
sorted_arr = [1, 3, 5, 7, 8, 10, 13]
print(binary_search(sorted_arr, 10))  # Output: 5
