class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        i, j = 0, 0
        hs = {}
        maxL = 0

        while j < n:
            if s[j] in hs and hs[s[j]] >= i:
                i = hs[s[j]] + 1

            hs[s[j]] = j
            j += 1

            maxL = max(maxL, j - i)

        return maxL