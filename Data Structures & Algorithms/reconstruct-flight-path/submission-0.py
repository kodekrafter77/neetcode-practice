from collections import defaultdict
from heapq import heappush, heappop, heapify


class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        g = defaultdict(list)
        for src, dst in tickets:
            g[src].append(dst)
        
        for src in g:
            heapify(g[src])
        
        circuit = []
        stack = ["JFK"]

        while stack:
            cur = stack[-1]
            if g[cur]:
                nxt = heappop(g[cur])
                stack.append(nxt)
            else:
                circuit.append(stack.pop())
        
        return circuit[::-1]
       