from heapq import heappop, heappush


class MedianFinder:

    def __init__(self):
        self.minHeap = [] # large half
        self.maxHeap = [] # small half
        

    def addNum(self, num: int) -> None:
        heappush(self.maxHeap, -num)
        if self.maxHeap and self.minHeap and (-self.maxHeap[0]) > self.minHeap[0]:
            heappush(self.minHeap, -heappop(self.maxHeap))
        if len(self.maxHeap) > len(self.minHeap) + 1:
            heappush(self.minHeap, -heappop(self.maxHeap))
        if len(self.minHeap) > len(self.maxHeap) + 1:
            heappush(self.maxHeap, -heappop(self.minHeap))

        

    def findMedian(self) -> float:
        if len(self.maxHeap) > len(self.minHeap):
            return -self.maxHeap[0]
        if len(self.minHeap) > len(self.maxHeap):
            return self.minHeap[0]
        return (-self.maxHeap[0] + self.minHeap[0])/2.0
        