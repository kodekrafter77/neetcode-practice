class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if len(digits) == 0:
            return []

        dialer = ["", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"]
        res = []
        def backtrack(i, path):
            if len(path) == len(digits):
                res.append("".join(path))
                return
            for c in dialer[int(digits[i])]:
                path.append(c)
                backtrack(i + 1, path)
                path.pop()
        backtrack(0, [])
        return res
