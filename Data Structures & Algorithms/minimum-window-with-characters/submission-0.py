from collections import Counter, defaultdict


class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""

        freq_t = Counter(t)
        best_len = float("inf")
        best_l = 0
        l = 0
        start_pos = 0
        need = len(freq_t)
        have = 0

        freq_s = defaultdict(int)

        for r in range(len(s)):
            r_char = s[r]
            if r_char in freq_t:
                freq_s[r_char] += 1
                if freq_s[r_char] == freq_t[r_char]:
                    have += 1
            
            while have == need:
                if (r - l + 1) < best_len:
                    best_len = r - l + 1
                    best_l = l
                left_char = s[l]
                freq_s[left_char] -= 1

                if left_char in freq_t and freq_s[left_char] < freq_t[left_char]:
                    have -= 1
                l += 1
                            
        return "" if best_len == float("inf") else s[best_l : best_l + best_len]