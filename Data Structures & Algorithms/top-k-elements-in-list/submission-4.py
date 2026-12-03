class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        from collections import Counter
        ctr = Counter(nums)
        ctr = dict(sorted(ctr.items(), key=lambda item: item[1], reverse=True))
        keys = list(ctr.keys())
        ans = []
        for i in range(k):
            ans.append(keys[i])
        
        return ans