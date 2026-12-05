class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxpf = 0
        minBuy = prices[0]
        
        for i in range(len(prices)):
            minBuy = min(minBuy, prices[i])
            profit = prices[i] - minBuy
            maxpf = max(maxpf, profit)
        
        return maxpf