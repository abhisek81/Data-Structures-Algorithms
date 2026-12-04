def get_second_largest_number(arr):
    max_num = None
    second_max_num = None

    for num in arr:
        if max_num is None or num > max_num:
            second_max_num = max_num
            max_num = num
        elif num != max_num and (
            second_max_num is None or num > second_max_num
        ):
            second_max_num = num

    return second_max_num


# Examples
print(get_second_largest_number([20, 12, 18, 21, 30, 40, 40, 1, 9]))  # Output: 30
print(get_second_largest_number([3, 1]))                              # Output: 1
print(get_second_largest_number([-1, -2]))                            # Output: -2
print(get_second_largest_number([5, 5]))                              # Output: None
print(get_second_largest_number([]))                                  # Output: None
