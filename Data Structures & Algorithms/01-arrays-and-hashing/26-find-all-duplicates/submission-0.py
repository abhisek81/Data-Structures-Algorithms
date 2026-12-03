def find_duplicates(nums):
    seen = set()
    dups = set()

    for num in nums:
        if num in seen:
            dups.add(num)
        else:
            seen.add(num)

    return list(dups)

# Example
nums = [1, 2, 3, 2, 4, 1, 1, 5]
print(find_duplicates(nums))  # Output: [1, 2]
