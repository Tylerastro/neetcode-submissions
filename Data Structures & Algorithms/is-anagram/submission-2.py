class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
            
        s_counts = Counter(s)
        
        for c in t:
            if c not in s_counts:
                return False
            
            s_counts[c] -= 1

            if s_counts[c] < 0:
                return False

        return True