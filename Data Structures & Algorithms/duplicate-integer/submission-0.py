class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        res = False
        d = {}
        for num in nums:
            if num in d.keys():
                res=True
                break
            else:
                d[num]=1
        return res
        