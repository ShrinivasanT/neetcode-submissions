class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d={}
        seen={}
        for i in range(len(nums)):
            a = nums[i]
            d[a]=i
        for i in range(len(nums)):
            a = nums[i]
            dif=target - a
            if dif in seen:
                return [seen[dif],i]
            else:
                seen[a] = i

