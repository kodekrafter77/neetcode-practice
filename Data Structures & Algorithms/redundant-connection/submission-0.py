class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        self.parent = [i for i in range(len(edges) + 1)]
        self.rank = [1 for _ in range(len(edges) + 1)]

        def union(a, b):
            ra, rb = find(a), find(b)
            if ra == rb:
                return False
            if self.rank[ra] < self.rank[rb]:
                ra, rb = rb, ra
            self.parent[rb] = ra
            if self.rank[ra] == self.rank[rb]:
                self.rank[ra] += 1
            return True

        def find(a):
            if self.parent[a] != a:
                self.parent[a] = find(self.parent[a])
            return self.parent[a]
        
        for u, v in edges:
            if not union(u, v):
                return [u, v]
        
        return [-1, -1]