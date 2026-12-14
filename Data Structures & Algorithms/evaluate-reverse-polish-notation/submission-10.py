class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        ops = ["+", "-", "*", "/"]
        
        def opn(a, b, op):
            if op == "+":
                return a + b
            elif op == "-":
                return a - b
            elif op == "*":
                return a * b
            elif op == "/":
                return int(a / b)

        for t in tokens:
            if t in ops:
                r = int(stack.pop())
                l = int(stack.pop())
                o = opn(l, r, t)
                stack.append(str(o))
            else:
                stack.append(t)

        return int(stack[0])

