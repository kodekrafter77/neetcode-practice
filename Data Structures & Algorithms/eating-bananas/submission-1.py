from math import ceil

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        feasible = lambda k: sum(ceil(p/k) for p in piles) <= h
        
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