class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        mini = prices[0]
        maxProfit = 0
        for num in prices:
            mini = min(mini, num)
            maxProfit = max(num - mini, maxProfit)
        
        return maxProfit