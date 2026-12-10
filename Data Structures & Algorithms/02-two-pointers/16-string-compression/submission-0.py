"""
String Compression (run-length encoding)

Replace every run of the same character with the character followed by
how many times it repeats in a row. Every group gets a count, even a count of 1.

Examples
--------
Input: "aaabbc"        -> Output: "a3b2c1"
Input: "aabcccccaaa"   -> Output: "a2b1c5a3"   (the two 'a' runs are counted separately)
Input: "abc"           -> Output: "a1b1c1"     (no repeats, so every count is 1)
Input: "a"             -> Output: "a1"         (single character)
Input: "AAaa"          -> Output: "A2a2"       (case-sensitive: 'A' and 'a' differ)
Input: ""              -> Output: ""           (empty string)

Time: O(n), one pass over the string. Space: O(n) for the result.
"""


def string_compression(s):
    # Empty string: nothing to compress, so return an empty string right away
    if not s:
        return ""

    # List that collects one piece per group, such as "a3" or "b2".
    # Appending to a list and joining once at the end is faster than
    # adding to a string over and over (strings can't be changed in place).
    result = []

    # Length of the current run. It starts at 1 because the
    # first character, s[0], is already the first member of a group.
    count = 1

    # Walk from index 1 to the end. Starting at 1 means s[i - 1]
    # (the previous character) always exists.
    # Two pointers: i is the current character, i - 1 is the one before it.
    for i in range(1, len(s)):

        # Is the current character the same as the previous one?
        if s[i] == s[i - 1]:
            # Yes: the current run keeps going, so add 1 to its length
            count += 1

        else:
            # No: the previous run just ended at s[i - 1].
            # Write it down as "<character><count>", e.g. "a" + "3" -> "a3"
            result.append(s[i - 1] + str(count))

            # s[i] starts a new run, and it is that run's first character
            count = 1

    # When the loop ends, the last run hasn't been written yet, because
    # no "different" character came after it to trigger the else branch.
    # s[-1] is the last character of the string, the character of that run.
    result.append(s[-1] + str(count))

    # Glue all the pieces together with nothing between them:
    # ["a3", "b2", "c1"] -> "a3b2c1"
    return ''.join(result)


# ---------------------------------------------------------------------
# Walkthrough for s = "aaabbc"
#
#  i | s[i-1] | s[i] | same? | action                     | count | result
# ---+--------+------+-------+----------------------------+-------+-----------------
#  - |   -    |  -   |   -   | start                      |   1   | []
#  1 |   a    |  a   |  yes  | count += 1                 |   2   | []
#  2 |   a    |  a   |  yes  | count += 1                 |   3   | []
#  3 |   a    |  b   |  no   | append "a3", reset count   |   1   | ["a3"]
#  4 |   b    |  b   |  yes  | count += 1                 |   2   | ["a3"]
#  5 |   b    |  c   |  no   | append "b2", reset count   |   1   | ["a3", "b2"]
# end|        |      |       | append s[-1] + "1" -> "c1" |       | ["a3", "b2", "c1"]
#
# ''.join(result) -> "a3b2c1"
# ---------------------------------------------------------------------
