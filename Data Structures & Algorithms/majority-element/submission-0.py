class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        seen = None
        votes = 0

        for num in nums:
            if votes == 0:
                seen = num

            if num == seen:
                votes += 1
            else:
                votes -= 1
            
        return seen