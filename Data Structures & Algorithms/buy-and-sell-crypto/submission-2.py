class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfit = 0
        l = 0
        r = l+1
        while r < len(prices) and l < len(prices):
            profit = prices[r] - prices[l]
            maxProfit = max(profit, maxProfit)
            if prices[l] > prices[r]:
                l = r
                r = r + 1
            else:
                r = r + 1
            

        return maxProfit