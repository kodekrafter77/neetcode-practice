class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        for p, s in sorted(zip(position, speed), reverse=True):
            t = (target - p) / s
            while not stack or t > stack[-1]:
                stack.append(t)
        return len(stack)