import math

class Solution:

    def encode(self, strs: List[str]) -> str:
        postfix = ""
        for s in strs:
            postfix += ("0" * (3 - int(math.log10(len(s)))) if len(s) != 0 else "1") + str(len(s))
        return "".join(strs) + postfix + str(len(strs))
    
    def decode(self, s: str) -> List[str]:
        count_strs = int(s[-1])
        ptr_l = len(s) - count_strs * 4 - 1
        ptr_s = 0
        strs = []
        for i in range(count_strs):
            l = int(s[ptr_l: ptr_l + 4] if s else 0)
            substr = s[ptr_s: ptr_s + l]
            strs.append(substr)
            ptr_l += 4
            ptr_s += l
        
        return strs