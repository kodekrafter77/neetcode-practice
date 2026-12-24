from heapq import heappush, heappop, heapify

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [-s for s in stones]
        heapify(stones)
        x, y = 0, 0
        while len(stones) > 1:
            x = -heappop(stones)
            y = -heappop(stones)
            if x != y:
                heappush(stones, -(x - y))

        return -stones[0] if stones else 0
