class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res=defaultdict(int)
        for i in nums:
            res[i] +=1
        x=sorted(res.items(), key=lambda item: item[1],reverse=True)
        y=list()
        for i in range(k):
            y.append(x[i][0])
        return(y)