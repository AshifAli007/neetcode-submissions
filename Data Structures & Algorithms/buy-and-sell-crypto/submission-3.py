class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        r = l+1
        max_profit = 0
        while r < len(prices) and l < len(prices):
            buy = prices[l]
            sell = prices[r]

            profit = sell - buy
            max_profit = max(max_profit, profit)

            if buy > sell:
                l = r
                r += 1
            else:
                r += 1
        
        return max_profit
