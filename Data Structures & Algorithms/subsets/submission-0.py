class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []

        def backtrack(i, curr, res):
            if i == len(nums):
                res.append(curr[:])
                return
            curr.append(nums[i])
            backtrack(i + 1, curr, res)
            curr.pop()
            backtrack(i + 1, curr, res)
        
        backtrack(0, [], res)
        return res
