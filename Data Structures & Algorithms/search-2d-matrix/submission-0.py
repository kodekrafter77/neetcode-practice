class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows = len(matrix)
        cols = len(matrix[0])
        n = rows * cols
        l, r = 0, n - 1
        while l <= r:
            m = l + (r - l) // 2
            row = m // cols
            col = m % cols

            if matrix[row][col] == target:
                return True
            elif matrix[row][col] < target:
                l = m + 1
            else:
                r = m - 1
        return False