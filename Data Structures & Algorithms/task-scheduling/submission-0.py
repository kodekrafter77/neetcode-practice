from heapq import heappush, heappop
from collections import deque


class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        task_freq = {}
        for task in tasks:
            task_freq[task] = task_freq.get(task, 0) + 1

        heap = []
        for freq in task_freq.values():
            heappush(heap, -freq)
        
        cooldown = deque()
        time = 0

        while heap or cooldown:
            time += 1

            if not heap:
                time = cooldown[0][1]
            else:
                nfreq = heappop(heap)
                remaining = nfreq + 1
                if remaining < 0:
                    cooldown.append([remaining, time + n])
            if cooldown and cooldown[0][1] == time:
                heappush(heap, cooldown.popleft()[0])
        
        return time
