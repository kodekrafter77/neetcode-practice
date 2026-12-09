from math import ceil

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        n = len(piles)
        def feasible(k: int) -> bool:
            hours = sum(ceil(p/k) for p in piles)
            return hours <= h
        
        l, r = 1, max(piles)
        res = r
        while l <= r:
            m = l + (r - l) // 2
            if feasible(m):
                res = m
                r = m - 1
            else:
                l = m + 1
        
        return res