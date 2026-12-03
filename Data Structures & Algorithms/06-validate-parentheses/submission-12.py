class Solution:
    def isValid(self, s: str) -> bool:
        mapping = {')':'(','}':'{',']':'['}
        stack = [] #empty stack
        for ch in s:
            if ch in "([{":
                stack.append(ch)
            else:
                if not stack: #if empty
                    return False
                if mapping[ch] != stack[-1]:
                    return False
                stack.pop()
        if stack == []:
            return True
        else:
            return False
