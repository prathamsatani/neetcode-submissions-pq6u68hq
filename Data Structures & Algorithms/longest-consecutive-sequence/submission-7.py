class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        n = len(nums)
        if n < 1:
            return 0
        hs = {}
        for i, num in enumerate(nums):
            hs[num] = i
        
        count = maxCount = 1
        for num in hs:
            if num - 1 not in hs:
                k = num
                while k + 1 in hs:
                    count += 1
                    k += 1
                    if count > maxCount:
                        maxCount = count
                count = 1
        
        return maxCount