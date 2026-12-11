class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices) == 1:
            return 0

        slow = 0
        fast = 1

        max_profit = 0

        while slow <= len(prices) - 1:
            while fast <= len(prices) - 1:
                profit = prices[fast] - prices[slow]
                max_profit = max(max_profit, profit)
                fast += 1
            slow += 1
            fast = slow + 1
        
        return max_profit