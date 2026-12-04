class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        leftProd = [1]
        rightProd = [1]
        for i in range(1, n):
            leftProd.append(nums[i - 1] * leftProd[i - 1])
            rightProd.append(nums[n - i] * rightProd[i - 1])
        
        rightProd = rightProd[::-1]
        res = [leftProd[i] * rightProd[i] for i in range(n)]
        
        return res