class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        aux = [nums[0]]
        for i in range(1, len(nums)):
            aux.append(nums[i - 1] * nums[i])
            print(aux)
        
