class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        result = 0
        buy = prices[0]
        n = len(prices)
        for i in range(1, n):
            result = max(result, prices[i] - buy)
            if prices[i] < buy:
                buy = prices[i]
        return result