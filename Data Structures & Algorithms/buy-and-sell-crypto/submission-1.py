class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        low = prices[0]
        max_profit = 0

        for p in prices:
            low = min(low, p)
            max_profit = max(max_profit, p - low)
        
        return max_profit