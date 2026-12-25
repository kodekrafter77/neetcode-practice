class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        def backtrack(cur_parens, left, right):
            if len(cur_parens) == 2 * n:
                res.append("".join(cur_parens))
                return
            if left < n:
                cur_parens.append("(")
                backtrack(cur_parens, left + 1, right)
                cur_parens.pop()
            if right < left:
                cur_parens.append(")")
                backtrack(cur_parens, left, right + 1)
                cur_parens.pop()
        
        backtrack([], 0, 0)
        return res