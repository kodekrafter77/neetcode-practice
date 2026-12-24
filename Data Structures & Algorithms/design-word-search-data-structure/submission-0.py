class TrieNode:
    def __init__(self):
        self.children = {}
        self.end_word = False

class WordDictionary:

    def __init__(self):
        self.root: TrieNode = TrieNode()
        

    def addWord(self, word: str) -> None:
        self._insert(word)

    def _insert(self, word):
        node = self.root
        for c in word:
            node.children[c] = node.children.get(c, TrieNode())
            node = node.children[c]
        node.end_word = True
        

    def search(self, word: str) -> bool:
        def dfs(i, node):
            if i == len(word):
                return node.end_word
            c = word[i]
            if c == '.':
                return any(dfs(i + 1, child) for child in node.children.values())
            if c not in node.children:
                return False
            return dfs(i + 1, node.children[c])
        return dfs(0, self.root)
