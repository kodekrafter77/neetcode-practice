class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        self.parent = [i for i in range(n)]
        self.rank = [1 for _ in range(n)]
        self.count = n

        def union(a, b):
            root_a, root_b = find(a), find(b)
            if root_a != root_b:
                if self.rank[root_a] < self.rank[root_b]:
                    root_a, root_b = root_b, root_a
                self.parent[root_b] = root_a
                if self.rank[root_a] == self.rank[root_b]:
                    self.rank[root_a] += 1
                self.count -= 1
                return True
            return False
        
        def find(a):
            if self.parent[a] != a:
                self.parent[a] = find(self.parent[a])
            return self.parent[a]

        for u, v in edges:
            if not union(u, v):
                return False
        return self.count == 1
            