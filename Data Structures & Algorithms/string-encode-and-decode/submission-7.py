class Solution:

    def encode(self, strs: List[str]) -> str:
        if not strs: return "^"
        return '~'.join(strs)

    def decode(self, s: str) -> List[str]:
        if s == "^": return []
        if not s or s == "" or len(s) == 0:
            return [""]
        return list(s.split('~'))