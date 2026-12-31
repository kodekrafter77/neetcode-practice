from collections import deque


class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        words = set(wordList)

        if endWord not in words:
            return 0

        count = 0

        patterns = {}

        words.add(beginWord)

        def gen_pattern(word):
            patts = []
            for i in range(len(word)):
                patts.append(word[:i] + "*" + word[i + 1:])
            return patts

        for word in words:
            for patt in gen_pattern(word):
                patterns[patt] = patterns.get(patt, [])
                patterns[patt].append(word)

        
        q = deque([beginWord])
        visited = set()
        visited.add(beginWord)
        while q:
            n = len(q)
            for _ in range(n):
                cur_word = q.popleft()
                if cur_word == endWord:
                    return count + 1
                cur_patterns = gen_pattern(cur_word)
                for patt in cur_patterns:
                    for nei in patterns[patt]:
                        if nei in visited:
                            continue
                        q.append(nei)
                        visited.add(nei)
            count += 1
            
        return 0

