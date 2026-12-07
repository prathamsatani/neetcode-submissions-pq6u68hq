class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        from collections import Counter
        ctr = Counter(nums)
        res = []
        for K, V in ctr.items():
            if V >= k:
                res.append(K)

        return res