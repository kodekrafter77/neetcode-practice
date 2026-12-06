class Solution:
    def isValid(self, s: str) -> bool:
        open_b, close_b = "({[", ")}]"
        stack = []
        for c in s:
            if c in open_b:
                stack.append(c)
            elif c in close_b:
                try:
                    if open_b.index(stack[-1]) != close_b.index(c):
                        return False
                except:
                    return False

                if stack: stack.pop()
                else: return False
        return False if stack else True