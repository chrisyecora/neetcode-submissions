class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfit = 0
        l = 0
        r = 1
        while r < len(prices):
            if prices[r] < prices[l]:
                # better buy price
                l = r
            else:
                # potentially better sell price
                maxProfit = max(maxProfit, (prices[r] - prices[l]))
            r += 1
        return maxProfit
