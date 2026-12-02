class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        l = 0
        last_seen = {}
        longest_substr = 0

        for r in range(n):
            rchar = s[r]
            if rchar in last_seen:
                l = max(last_seen[rchar] + 1, l)
            last_seen[rchar] = r
            longest_substr = max(longest_substr, r - l + 1)
        
        return longest_substr
