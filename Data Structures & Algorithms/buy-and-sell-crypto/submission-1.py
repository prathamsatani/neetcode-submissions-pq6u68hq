class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        curMin = float("inf")
        maxDiff = float("-inf")
        for num in prices:
            curMin = min(num, curMin)
            maxDiff = max(num - curMin, maxDiff)
        
        return maxDiff