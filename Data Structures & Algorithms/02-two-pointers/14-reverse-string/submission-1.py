def reverse_string_manual(text):
    """Reverse a string using two pointers, without slicing."""
    chars = list(text)          # "abc" -> ['a', 'b', 'c'] (mutable copy)

    left = 0                    # pointer at the first character
    right = len(chars) - 1      # pointer at the last character

    # Keep swapping until the pointers meet in the middle.
    while left < right:
        # Swap the two characters in one line (Python tuple unpacking).
        chars[left], chars[right] = chars[right], chars[left]
        left += 1               # move the left pointer forward
        right -= 1              # move the right pointer backward

    # "".join(list) glues the characters back into a single string.
    return "".join(chars)

print(reverse_string_manual("Snowflake"))  # ekalfwonS
