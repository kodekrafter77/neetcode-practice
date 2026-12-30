class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        self.parent = [i for i in range(n)]
        self.rank = [1 for _ in range(n)]
        self.count = n

        def union(a, b):
            ra, rb = find(a), find(b)

            if ra == rb:
                return False
            
            if self.rank[ra] < self.rank[rb]:
                ra, rb = rb, ra
            self.parent[rb] = ra
            if self.rank[ra] == self.rank[rb]:
                self.rank[ra] += 1
            self.count -= 1
            return True
        
        def find(a):
            if self.parent[a] != a:
                self.parent[a] = find(self.parent[a])
            return self.parent[a]

        
        for u, v in edges:
            union(u, v)
        
        return self.count