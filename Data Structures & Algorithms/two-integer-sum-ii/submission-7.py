class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        n = len(target)
        for i, num in enumerate(nums):
            comp = target - num
            idx = self.binarySearch(nums, i + 1, n - 1)
            if idx >= 0:
                return [i, idx]
            else:
                return [-1, -1]