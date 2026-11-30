class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        best = 0
        for num in s:
            if num - 1 in s: continue
            curr_len = 1
            while num + curr_len in s:
                curr_len += 1
            best = max(best, curr_len)
        return best