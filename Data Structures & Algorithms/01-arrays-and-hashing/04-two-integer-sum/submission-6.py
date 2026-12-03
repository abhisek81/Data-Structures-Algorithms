def get_two_sum(nums, target):
    seen = {}

    for index, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], index]
        seen[num] = index

    return []

# Example
nums = [1, 2, 11, 15, 7]
target = 9
print(get_two_sum(nums, target))  # Output: [1, 4]
