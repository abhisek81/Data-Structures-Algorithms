class Solution:
    def isValid(self, s: str) -> bool:
        mapping = {')':'(','}':'{',']':'['}
        stack = [] #empty stack
        for ch in s:
            if ch in mapping: #checking if it is closing bracket
                if not stack: #if stack is empty
                    return False
                if mapping[ch] != stack[-1]:
                    return False
                stack.pop()
            else:  #if opening bracket , add to stack
                stack.append(ch)
        
        if stack == []:
            return True
        else:
            return False
