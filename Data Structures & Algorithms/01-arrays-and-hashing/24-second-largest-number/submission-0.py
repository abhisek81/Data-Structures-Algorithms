def get_second_largest_number(arr):
    max_num = float('-inf')
    second_max_num = float('-inf')

    for num in arr:
        if num > max_num:
            second_max_num = max_num
            max_num = num
        elif num > second_max_num and num != max_num:
            second_max_num = num

    return second_max_num if second_max_num != float('-inf') else None

# Example
arr = [20, 12, 18, 21, 30, 40, 40, 1, 9]
print(get_second_largest_number(arr))  # Output: 30
