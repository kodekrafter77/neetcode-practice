class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res: List[List[str]] = []
        groups = {}

        for s in strs:
            t = str(sorted(s))
            groups[t] = groups.get(t, [])
            groups[t].append(s)
        
        for _,v in groups.items():
            res.append(v)

        return res