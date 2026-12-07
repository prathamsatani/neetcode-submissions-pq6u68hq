class Solution:
    def isValid(self, s: str) -> bool:
        mapping = {
            "}": "{",
            "]": "[",
            ")": "("
        }
        stack = []
        for c in s:
            if c == "[" or c == "{" or c == "(":
                stack.append(c)
            elif c == "]" or c == "}" or c == ")":
                if mapping[c] == stack[-1]:
                    stack.pop()
                else:
                    stack.append(c)
        
        if len(stack) == 0:
            return True
        else:
            return False
