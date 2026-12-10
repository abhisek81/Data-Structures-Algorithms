"""
String Decompression (reverse of run-length encoding)

The input is a compressed string made of groups: a character followed by
the number of times it repeats, e.g. "a3" means "aaa". Expand every group
and return the original string. A count can have more than one digit.

Examples
--------
Input: "a3b1c2"      -> Output: "aaabcc"
Input: "a2b1c5a3"    -> Output: "aabcccccaaa"   (the same letter can appear in two groups)
Input: "x12"         -> Output: "xxxxxxxxxxxx"  (multi-digit count: 12, not 1 then 2)
Input: "a1b1c1"      -> Output: "abc"           (every count is 1)
Input: "A2a2"        -> Output: "AAaa"          (case-sensitive)
Input: ""            -> Output: ""              (empty string)

Every character must be followed by a count. An input like "abc"
(no digits) would fail at int("") with a ValueError.

Time: O(n + m), where n is the input length and m is the output length.
"""


def decompress(s):
    # The decompressed string is built up here, one group at a time
    result = ""

    # i is a pointer that walks through the compressed string from left to right
    i = 0

    # Outer loop: each pass handles one whole group, such as "a3" or "x12"
    while i < len(s):

        # The first item of every group is the character to repeat
        char = s[i]

        # Step past the character, so i now points at the first digit of the count
        i += 1

        # The count is collected as a string first, because it may have
        # several digits (e.g. "12"); it's turned into a number afterwards
        count = ""

        # Inner loop: keep reading while there are characters left AND the
        # current one is a digit. It stops at the next letter (the next group)
        # or at the end of the string.
        # Checking i < len(s) first stops s[i] from going out of range.
        while i < len(s) and s[i].isdigit():
            # Add this digit to the end of the count, e.g. "1" + "2" -> "12"
            count += s[i]

            # Move to the next character
            i += 1

        # Turn the digits into a number and repeat the character that many times.
        # In Python, "a" * 3 gives "aaa". Then add it to the end of the result.
        result += char * int(count)

    # Every group has been expanded, so the result is the original string
    return result


# ---------------------------------------------------------------------
# Walkthrough for s = "a3b1c2"   (indexes: a=0, 3=1, b=2, 1=3, c=4, 2=5)
#
# group | char | digits read | count | char * int(count) | result   | i after
# ------+------+-------------+-------+-------------------+----------+--------
#   1   |  a   | s[1] = "3"  | "3"   | "aaa"             | "aaa"    |   2
#   2   |  b   | s[3] = "1"  | "1"   | "b"               | "aaab"   |   4
#   3   |  c   | s[5] = "2"  | "2"   | "cc"              | "aaabcc" |   6
#
# i = 6 is not < len(s) = 6, so the outer loop ends -> returns "aaabcc"
#
# For s = "x12" the inner loop reads both digits before stopping:
#   char = "x", count = "1" -> "12", so the result is "x" * 12
# ---------------------------------------------------------------------


s = "a3b1c2"
print(decompress(s))  # Output: aaabcc
