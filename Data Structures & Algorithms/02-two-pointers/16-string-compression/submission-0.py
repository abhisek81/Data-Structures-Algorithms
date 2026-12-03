def string_compression(s):
    # Empty string: nothing to compress
    if not s:
        return ""

    result = []    # pieces like "a3", "b1"
    count = 1      # the first character is counted already

    # Start at index 1, so s[i - 1] always exists
    for i in range(1, len(s)):
        if s[i] == s[i - 1]:
            # Same as the previous character → the group continues
            count += 1
        else:
            # Different → the previous group ended, so write it down
            result.append(s[i - 1] + str(count))
            count = 1   # a new group starts with this character

    # The last group never meets a "different" character,
    # so it's written here, after the loop
    result.append(s[-1] + str(count))

    return ''.join(result)
