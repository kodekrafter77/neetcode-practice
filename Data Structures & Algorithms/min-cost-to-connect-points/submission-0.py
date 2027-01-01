from collections import defaultdict
from heapq import heappop, heappush

class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        g = defaultdict(list)
        n = len(points)

        manhattan_dist = lambda x1, y1, x2, y2: abs(x1 - x2) + abs(y1 - y2)

        for i in range(n):
            for j in range(i + 1, n):
                d = manhattan_dist(points[i][0], points[i][1], points[j][0], points[j][1])
                g[i].append((d, j))
                g[j].append((d, i))

        heap = [(0, 0)]
        visited = set()

        total = 0

        while len(visited) < n:
            dist, node = heappop(heap)
            if node in visited:
                continue
            total += dist
            visited.add(node)
            for cost, nei in g[node]:
                if nei not in visited:
                    heappush(heap, (cost, nei))
              
        return total 

