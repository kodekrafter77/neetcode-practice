from heapq import heappush, heappop
from collections import defaultdict


class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        g = defaultdict(list)
        for u, v, t in times:
            g[u].append((v, t))
        
        dist = [float("inf")] * (n + 1)
        dist[k] = 0
        heap = [(0, k)]
        while heap:
            time, node = heappop(heap)
            if time > dist[node]:
                continue
            for nei, t in g[node]:
                d = time + t
                if d < dist[nei]:
                    dist[nei] = d
                    heappush(heap, (d, nei))

        return -1 if any(dist[i] == float("inf") for i in range(1, n + 1)) else max(dist[1:])
