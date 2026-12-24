from heapq import heappop, heappush

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        counts = [0] * 2001
        for num in nums:
            counts[num + 1000] += 1
        
        for i in range(2000, -1, -1):
            k -= counts[i]
            if k <= 0:
                return i - 1000
        
        return 0

        # k = len(nums) - k

        # def quickSelect(l, r):
        #     pivot, p = nums[r], l
        #     for i in range(l, r):
        #         if nums[i] <= pivot:
        #             nums[p], nums[i] = nums[i], nums[p]
        #             p += 1
        #     nums[p], nums[r] = nums[r], nums[p]

        #     if p > k:
        #         return quickSelect(l, p - 1)
        #     elif p < k:
        #         return quickSelect(p + 1, r)
        #     else:
        #         return nums[p]
        # return quickSelect(0, len(nums) - 1)



    def findKthLargestMinHeap(self, nums: List[int], k: int) -> int:
        heap = []
        for num in nums:
            heappush(heap, num)
            if len(heap) > k:
                heappop(heap)
        return heap[0]

        