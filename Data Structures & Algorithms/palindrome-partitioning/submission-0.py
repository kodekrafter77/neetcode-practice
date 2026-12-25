class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        def is_palindrome(l, r):
            while l <= r:
                if s[l] != s[r]:
                    return False
                l += 1
                r -= 1
            return True
        
        def backtrack(start, path):
            if start >= len(s):
                res.append(path[:])
                return
            for l in range(len(s) - start):
                if is_palindrome(start, start + l):
                    backtrack(start + l + 1, path + [s[start: start + l + 1]])
        
        backtrack(0, [])
        return res