class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxpf = 0
        l, r = 0, len(prices) - 1

        while l < r:
            profit = prices[r] - prices[l]
            maxpf = max(maxpf, profit)

            if prices[l] > prices[r]:
                l += 1
            else:
                r -= 1
        return maxpf