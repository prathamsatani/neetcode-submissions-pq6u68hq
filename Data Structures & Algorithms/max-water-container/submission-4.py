class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        i, j = 0, n - 1
        
        maxArea = 0
        while i <= j:
            area = min(heights[j], heights[i]) * abs(j - i)
            maxArea = max(area, maxArea)
            if heights[i] < heights[j]:
                i += 1
            else:
                j -= 1
        
        return maxArea