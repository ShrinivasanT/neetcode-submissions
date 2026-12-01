class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d={}
        arr=[]
        res = []
        for i in nums:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        for i in range(0,k):
            sc = max(d,key=d.get)
            res.append(sc)
            temp=d.pop(sc)
        return res

                



        