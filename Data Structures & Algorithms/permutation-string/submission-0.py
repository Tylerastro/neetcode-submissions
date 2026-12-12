class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)
        if n > m:
            return False

        needed = [0] * 26
        window = [0] * 26
        for i in range(n):
            needed[ord(s1[i]) - 97] += 1
            window[ord(s2[i]) - 97] += 1

        if needed == window:
            return True

        for i in range(n, m):
            window[ord(s2[i]) - 97] += 1
            window[ord(s2[i - n]) - 97] -= 1

            if window == needed:
                return True
        
        return False