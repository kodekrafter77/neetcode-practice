class MinStack:

    def __init__(self):
        self.min_val = float("inf")
        self.stack = []

    def push(self, val: int) -> None:
        if not self.stack:
            self.stack.append(0)
            self.min_val = val
        else:
            self.stack.append(val - self.min_val)
            if val < self.min_val:
                self.min_val = val

    def pop(self) -> None:
        if not self.stack:
            return
        
        p = self.stack.pop()
        if p < 0:
            self.min_val -= p
        

    def top(self) -> int:
        t = self.stack[-1]
        if t > 0:
            return t + self.min_val
        else:
            return self.min_val

    def getMin(self) -> int:
        return self.min_val        
