class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows = len(board)
        cols = len(board[0])

        def backtrack(row, col, i):
            if i == len(word):
                return True
            if not (0 <= row < rows and 0 <= col < cols):
                return False
            if board[row][col] != word[i]:
                return False
            t = board[row][col]
            board[row][col] = '#'
            found = (backtrack(row + 1, col, i + 1) or
                     backtrack(row - 1, col, i + 1) or
                     backtrack(row, col + 1, i + 1) or
                     backtrack(row, col - 1, i + 1))
            board[row][col] = t
            return found
        

        for r in range(rows):
            for c in range(cols):
                if board[r][c] == word[0] and backtrack(r, c, 0):
                    return True
        return False


                    
