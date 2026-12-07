class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        res = []
        ctr = 0
        for i in range(n):
            ctr = 1
            for j in range(i + 1, n):
                if temperatures[j] > temperatures[i]:
                    res.append(ctr)
                    break
                else:
                    ctr += 1
        
        return res