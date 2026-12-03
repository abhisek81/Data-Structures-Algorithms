def first_non_repeating(nums):
    frequency = {}

    # First pass: count occurrences
    for num in nums:
        frequency[num] = frequency.get(num, 0) + 1

    # Second pass: find the first element with count == 1
    for num in nums:
        if frequency[num] == 1:
            return num

    return None

# Example
nums = [2, 3, 4, 2, 3, 5]
print(first_non_repeating(nums))  # Output: 4
