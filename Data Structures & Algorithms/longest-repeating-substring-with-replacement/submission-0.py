class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        counts = [0] * 26
        res = 0

        for right, char in enumerate(s):
            counts[ord(char) - 65] += 1
            while (right - left + 1) - max(counts) > k:
                counts[ord(s[left]) - 65] -= 1
                left += 1

            res = max(res, (right - left + 1))
        return res