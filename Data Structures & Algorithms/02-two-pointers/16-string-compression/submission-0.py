"""
String Compression

Replace every run of the same character with the character followed by
how many times it repeats in a row. Every group gets a count, even 1.

Examples:
    "aaabbc"      -> "a3b2c1"
    "aabcccccaaa" -> "a2b1c5a3"
    "abc"         -> "a1b1c1"
    ""            -> ""

Pseudocode:
    If the string is empty, return an empty string.
    Start with an empty result list and a count of 1.
    For each character from the second one to the end:
        If it is the same as the previous character, add 1 to the count.
        Otherwise, add the previous character and its count to the result,
        and reset the count to 1.
    Add the last character and its count to the result.
    Join the result into one string and return it.

Time: O(n)    Space: O(n)
"""


def string_compression(s):
    if not s:
        return ""

    result = []
    count = 1  # the first character is already counted

    for i in range(1, len(s)):
        if s[i] == s[i - 1]:
            count += 1
        else:
            # the previous run has ended, so record it
            result.append(s[i - 1] + str(count))
            count = 1

    # the last run is never followed by a different character, so add it here
    result.append(s[-1] + str(count))

    return ''.join(result)
