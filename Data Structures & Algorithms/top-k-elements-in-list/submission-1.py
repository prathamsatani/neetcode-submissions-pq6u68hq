from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        ctr = dict(Counter(nums))
        
        elems = []
        for key, val in ctr.items():
            if val >= k:
                elems.append(key)
        
        return elems