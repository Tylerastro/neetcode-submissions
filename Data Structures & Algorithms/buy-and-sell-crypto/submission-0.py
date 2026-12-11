class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        dp = [prices[0], 0]

        for p in prices:
            if p > dp[0]:
                dp[1] = max(p - dp[0], dp[1])
            else:
                dp[0] = p
        
        return dp[1]