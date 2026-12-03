def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

# Example
arr = [1, 2, 5, 7, 15, 11, 12]
print(linear_search(arr, 15))  # Output: 4
