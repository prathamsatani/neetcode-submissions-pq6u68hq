class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        hs = set()
        i, j = 0, 0
        longest = 0

        while j < n:
            if s[j] not in hs:
                longest = max(longest, j - i + 1)
                hs.add(s[j])
                j += 1
            else:
                hs.remove(s[i])
                i += 1
        
        return longest