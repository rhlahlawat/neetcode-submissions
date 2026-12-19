class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n=len(temperatures)
        otpt = [0]*n
        for i in range(n-2, -1, -1):
            j = i + 1
            while (j<n and temperatures[j] <= temperatures[i]):
                if otpt[j]==0:
                    j=n
                    break
                else:
                    j = otpt[j] + j
            if j<n:
                otpt[i] = j-i
            #if j==n:
            #    otpt[i] = 0 
        return otpt