class TrieNode:
    def __init__(self):
        self.children = {}
        self.end_word = False

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        self.root = TrieNode()

        for word in words:
            self._insert(word)

        self.rows, self.cols = len(board), len(board[0])
        visited = set()
        res = []

        dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        def dfs(r, c, node, prefix, visited):
            if (r < 0 or r >= self.rows or c < 0 or c >= self.cols
                or board[r][c] not in node.children 
                or (r, c ) in visited
            ):
                return

            visited.add((r, c))
            next_node = node.children[board[r][c]]
            prefix += board[r][c]

            if next_node.end_word:
                res.append(prefix)
                next_node.end_word = False
            
            for dr, dc in dirs:
                dfs(r + dr, c + dc, next_node, prefix, visited)
            
            visited.remove((r, c))

        for r in range(self.rows):
            for c in range(self.cols):
                dfs(r, c, self.root, "", visited)
        
        return res


    def _insert(self, word):
        node = self.root
        for c in word:
            if c not in node.children:
                node.children[c] = TrieNode()
            node = node.children[c]
        node.end_word = True
