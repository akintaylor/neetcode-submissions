class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices) == 1:
            return 0

        buy = 0
        sell = 1

        max_profit = 0

        while buy <= len(prices) - 1:
            while sell <= len(prices) - 1:
                profit = prices[sell] - prices[buy]
                max_profit = max(max_profit, profit)
                sell += 1
            buy += 1
            sell = buy + 1
        
        return max_profit