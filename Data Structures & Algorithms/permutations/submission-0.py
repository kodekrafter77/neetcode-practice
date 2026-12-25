class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        result = []
        n = len(nums)
        def backtrack(idx):
            if(idx >= n):
                result.append(nums[:])
                return
            for i in range(idx, n):
                nums[i], nums[idx] = nums[idx], nums[i]
                backtrack(idx+1)
                nums[i], nums[idx] = nums[idx], nums[i]

        backtrack(0)
        return result