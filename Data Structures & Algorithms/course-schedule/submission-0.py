from collections import deque


class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = {}
        indegree = [0] * numCourses
        for u, v in prerequisites:
            graph[v] = graph.get(v, [])
            graph[v].append(u)
            indegree[u] += 1
        
        q = deque()

        for course in range(numCourses):
            if indegree[course] == 0:
                q.append(course)
        count = 0

        while q:
            course = q.popleft()
            count += 1
            for adj_course in graph.get(course, []):
                indegree[adj_course] -= 1
                if indegree[adj_course] == 0:
                    q.append(adj_course)
        # print(f"count = {count}")
        return False if count != numCourses else True
