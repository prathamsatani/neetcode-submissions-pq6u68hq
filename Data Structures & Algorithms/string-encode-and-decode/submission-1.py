class Solution:

    def encode(self, strs: List[str]) -> str:
        string = "".join(strs)
        string += "5"
        return string

        
    def decode(self, s: str) -> List[str]:
        if len(s) == 1:
            return [""]
        stride_len = int(s[-1])
        strides = len(s) // stride_len

        string = s[:-1]
        strs = []
        for i in range(0, len(s) - 1, stride_len):
            strs.append(string[i:i+stride_len])
        
        return strs