"""
Problem: Valid Palindrome

Given a string s, return True if it reads the same forwards and
backwards, otherwise return False.
- Only letters (A-Z, a-z) and digits (0-9) count; skip everything else.
- Uppercase and lowercase are treated as the same.

Example 1:
    Input:  s = "Was it a car or a cat I saw?"
    Output: True
    Why:    after cleaning it becomes "wasitacaroracatisaw",
            which is the same reversed.

Example 2:
    Input:  s = "tab a cat"
    Output: False
    Why:    after cleaning it becomes "tabacat",
            and reversed that is "tacabat".

Example 3:
    Input:  s = " ,."
    Output: True
    Why:    nothing is left after cleaning, and an empty
            string counts as a palindrome.

Approach: two pointers
- Put one pointer at the start and one at the end,
  and move them toward each other.
- Each pointer skips over anything that isn't a letter or digit.
- Compare the two characters ignoring case.
- A mismatch means it's not a palindrome.
- If the pointers meet without a mismatch, it is one.
"""
class Solution:
    def isPalindrome(self, s: str) -> bool:
        l = 0
        r = len(s) - 1

        while l < r:
            while l < r and not s[l].isalnum():
                l = l + 1
            while l < r and not s[r].isalnum():
                r = r - 1
            if s[l].lower() != s[r].lower():
                return False
            l = l + 1
            r = r - 1
        return True
