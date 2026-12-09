class Solution:
    def encode(self, strs: List[str]) -> str:
        res = ""

        for s in strs:
            res += f"{len(s):03d}{s}"
        return res

    def decode(self, s: str) -> List[str]:
        i = 0
        n = len(s)
        res = []
        while i < n:
            prefix = s[i : i + 3]
            prefix = int(prefix)
            word = s[i+3:i+3+prefix]
            res.append(word)

            i = i+3+prefix
        
        return res
