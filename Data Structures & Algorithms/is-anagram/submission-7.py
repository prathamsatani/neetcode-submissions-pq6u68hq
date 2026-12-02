from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        ctr = Counter(s)
        for char in t:
            if char in ctr and ctr[char] > 0:
                ctr[char] -= 1
            else:
                return False
        
        for k, v in ctr.items():
            if v > 0:
                return False
        
        return True