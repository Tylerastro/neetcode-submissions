class Solution:
    def minWindow(self, s: str, t: str) -> str:
        n, m = len(s), len(t)

        if n < m:
            return ""

        need = Counter(t)
        left = 0
        missing = m
        best_l, best_len = 0, float("inf")

        for right, char in enumerate(s):
            if need[char] > 0:
                missing -= 1
            need[char] -= 1
                
            while missing == 0:
                if right - left + 1 < best_len:
                    best_l, best_len = left, right - left + 1
                lc = s[left]
                need[lc] += 1
                if need[lc] > 0:
                    missing += 1
                left += 1
        
        return s[best_l:best_l+best_len] if best_len != float("inf") else ""

                