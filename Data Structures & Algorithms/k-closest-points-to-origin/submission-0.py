from heapq import heappush, heappop

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        for x, y in points:
            curr_dist = x*x + y*y
            heappush(heap, (-curr_dist, x, y))
            if len(heap) > k:
                heappop(heap)
        return [[x, y] for _, x, y in heap]