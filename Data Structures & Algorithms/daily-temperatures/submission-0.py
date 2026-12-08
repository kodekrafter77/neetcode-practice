class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        
        result: list[int] = [0] * n

        stack = []

        i = 0

        while i < n:
            while stack and temperatures[stack[-1]] < temperatures[i]:
                prev = stack.pop()
                result[prev] = i - prev
            
            stack.append(i)
            i += 1



        return result