def reverse_string_slice(text):
    """Reverse a string using slicing."""
    # start and stop are empty (so: the whole string); step -1 walks backwards.
    return text[::-1]

print(reverse_string_slice("Snowflake"))  # ekalfwonS
