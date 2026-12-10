"""
String Decompression

The input is made of groups: a character followed by how many times it
repeats, e.g. "a3" means "aaa". Expand every group and return the result.
A count can have more than one digit.

Examples:
    "a3b1c2"   -> "aaabcc"
    "a2b1c5a3" -> "aabcccccaaa"
    "x12"      -> "xxxxxxxxxxxx"
    ""         -> ""

Pseudocode:
    Start with an empty result and a pointer at the start of the string.
    While the pointer has not reached the end:
        Read the character at the pointer and move forward one step.
        Read every digit that follows and join them into the count.
        Add the character, repeated count times, to the result.
    Return the result.

Time: O(n + m), where m is the length of the output
"""


def decompress(s):
    result = ""
    i = 0

    while i < len(s):
        char = s[i]
        i += 1

        # read all the digits, so counts like "12" work
        count = ""
        while i < len(s) and s[i].isdigit():
            count += s[i]
            i += 1

        result += char * int(count)

    return result


s = "a3b1c2"
print(decompress(s))  # Output: aaabcc
