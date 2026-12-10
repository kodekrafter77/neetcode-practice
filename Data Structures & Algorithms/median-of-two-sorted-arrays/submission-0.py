class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        A, B = nums1, nums2
        total = len(A) + len(B)
        half = total // 2

        # Make A the shorter array
        if len(B) < len(A):
            A, B = B, A

        # Binary search on A. `i` = number of elements taken from A's left part.
        l, r = 0, len(A)
        while l <= r:
            i = (l + r) // 2          # elements from A on the left
            j = half - i              # elements from B on the left

            # j could be out of [0, len(B)]; clamp by adjusting i
            if j < 0:
                r = i - 1
                continue
            if j > len(B):
                l = i + 1
                continue

            Aleft  = A[i - 1] if i > 0 else float("-inf")
            Aright = A[i]     if i < len(A) else float("inf")
            Bleft  = B[j - 1] if j > 0 else float("-inf")
            Bright = B[j]     if j < len(B) else float("inf")

            if Aleft <= Bright and Bleft <= Aright:
                if total % 2:                       # odd -> single middle
                    return min(Aright, Bright)
                return (max(Aleft, Bleft) + min(Aright, Bright)) / 2.0
            elif Aleft > Bright:                     # i too big
                r = i - 1
            else:                                    # Bleft > Aright -> i too small
                l = i + 1

        raise ValueError("unreachable")