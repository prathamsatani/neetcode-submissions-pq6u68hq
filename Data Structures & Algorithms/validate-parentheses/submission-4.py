class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        mapp = {
            "}": "{",
            ")": "(",
            "]": "["
        }

        for char in s:
            if len(stack) > 0 and char in mapp and stack[-1] == mapp[char]:
                    stack.pop()
            else:
                stack.append(char)
        
        if len(stack) == 0:
            return True
        else:
            return False