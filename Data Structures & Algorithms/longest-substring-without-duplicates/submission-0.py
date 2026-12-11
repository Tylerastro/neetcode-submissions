class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        window_set = set()
        res = 0

        for right in range(len(s)):
            char = s[right]
            while char in window_set:
                window_set.remove(s[left])
                left += 1
            window_set.add(char)
            res = max(right - left + 1, res)

        return res
