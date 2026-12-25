class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        def backtrack(i, path, curr_sum, res):
            if curr_sum == target:
                res.append(path[:])
                return
            
            if curr_sum > target or i >= len(candidates):
                return
            
            path.append(candidates[i])
            backtrack(i + 1, path, curr_sum + candidates[i], res)
            path.pop()

            while  (i + 1 < len(candidates) 
                and candidates[i] == candidates[i + 1]):
                i += 1

            backtrack(i + 1, path, curr_sum, res)
        
        res = []
        candidates.sort()
        backtrack(0, [], 0, res)
        return res