class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}

        for s in strs:
            t = str(sorted(s))
            groups[t] = groups.get(t, [])
            groups[t].append(s)
       
        return list(groups.values())