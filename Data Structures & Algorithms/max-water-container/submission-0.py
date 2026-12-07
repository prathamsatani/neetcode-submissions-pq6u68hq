class Solution:
    def maxArea(self, heights: List[int]) -> int:
        mAr = float("-inf")
        for i in range(len(heights) - 1):
            for j in range(i + 1, len(heights)):
                area = abs(j - i) * min(heights[j], heights[i])
                if area > mAr:
                    mAr = area
        
        return mAr