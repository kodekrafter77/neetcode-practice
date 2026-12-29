from collections import deque

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = {}
        indegree = [0] * numCourses

        for u, v in prerequisites:
            graph[v] = graph.get(v, [])
            graph[v].append(u)
            indegree[u] += 1
        
        q = deque()
        res = []

        for course in range(numCourses):
            if indegree[course] == 0:
                q.append(course)
        
        while q:
            course = q.popleft()
            res.append(course)
            for preq in graph.get(course, []):
                indegree[preq] -= 1
                if indegree[preq] == 0:
                    q.append(preq)

        return res if numCourses == len(res) else []
        