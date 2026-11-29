class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        seen_s = dict()
        seen_t = dict()

        for ch in s:
            if ch in seen_s:
                seen_s[ch] = seen_s[ch] + 1
            else:
                seen_s[ch] = 1
        
        for ch in t:
            if ch in seen_t:
                seen_t[ch] = seen_t[ch] + 1
            else:
                seen_t[ch] = 1
 
        return seen_s == seen_t