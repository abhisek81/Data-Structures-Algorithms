"""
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
