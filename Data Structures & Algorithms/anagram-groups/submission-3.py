class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hm = {}
        for s in strs:
            ctr = [0 for _ in range(26)]
            for char in s:
                ctr[ord(char) - 97] += 1
            
            ctr = tuple(ctr)
            if ctr in hm:
                hm[ctr].append(s)
            else:
                hm[ctr] = [s]
        
        return list(hm.values())