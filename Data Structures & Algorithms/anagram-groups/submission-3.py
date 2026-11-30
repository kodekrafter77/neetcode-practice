class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}

        for s in strs:
            t = str(sorted(s))
            if t not in groups:
                groups[t] = []
            groups[t].append(s)
       
        return list(groups.values())