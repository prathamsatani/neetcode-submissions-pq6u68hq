class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n1 = len(s1)
        n2 = len(s2)
        
        set1 = set(list(s1))
        i, j = 0, n1
        while j <= n2:
            set2 = set(list(s2[i:j]))
            if set2 == set1:
                return True

            j += 1
            i += 1
    
        return False