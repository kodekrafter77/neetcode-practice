class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        freq = {}
        for c in s1:
            freq[c] = 1 + freq.get(c, 0)

        matched = 0
        l = 0

        for r in range(len(s2)):
            # Add s2[r] to the window
            c = s2[r]
            if c in freq:
                freq[c] -= 1
                if freq[c] == 0:
                    matched += 1
                elif freq[c] == -1:
                    matched -= 1

            if matched == len(freq):
                return True

            # Shrink the window once it exceeds len(s1)
            if r >= len(s1) - 1:
                c = s2[l]
                l += 1
                if c in freq:
                    freq[c] += 1
                    if freq[c] == 0:
                        matched += 1
                    elif freq[c] == 1:
                        matched -= 1

        return False