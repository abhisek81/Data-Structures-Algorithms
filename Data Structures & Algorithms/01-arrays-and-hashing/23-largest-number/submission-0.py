def get_largest_number(arr):
    if not arr:
        return None
    max_num = arr[0]
    for num in arr:
        if num > max_num:
            max_num = num
    return max_num

# Example
arr = [20, 12, 18, 21, 30, 40, 1, 9]
print(get_largest_number(arr))  # Output: 40
