class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        t = [[] for _ in range(len(nums) + 1)]
        for num, cnt in freq.items():
            t[cnt].append(num)

        res = []
        for i in range(len(t) - 1, 0, -1):
            for num in t[i]:
                res.append(num)
                if len(res) == k:
                    return res
        return res