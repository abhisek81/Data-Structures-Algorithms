def reverse_string_concat(text):
    """Reverse a string by prepending each character.

    Looks fine, but it's slow for long strings: O(n^2) time.
    """
    result = ""
    for ch in text:
        result = ch + result   # creates a NEW string every iteration
    return result

print(reverse_string_concat("Snowflake"))  # ekalfwonS
