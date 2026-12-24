class TrieNode:
    def __init__(self):
        self.children: list[TrieNode] = [None] * 26
        self.end_word = False

class PrefixTree:

    def __init__(self):
        self.root: TrieNode = TrieNode()
        self.idx = lambda c : ord(c) - ord('a')
        

    def insert(self, word: str) -> None:
        node = self.root
       
        for c in word:
            i = self.idx(c)
            if not node.children[i]:
                node.children[i] = TrieNode()
            node = node.children[i]
        node.end_word = True

    def _walk(self, s: str):
        node = self.root
        for c in s:
            i = self.idx(c)
            if not node.children[i]:
                return None
            node = node.children[i]
        return node


  

    def search(self, word: str) -> bool:
        node = self._walk(word)
        return node is not None and node.end_word

    def startsWith(self, prefix: str) -> bool:
       return self._walk(prefix) is not None

        