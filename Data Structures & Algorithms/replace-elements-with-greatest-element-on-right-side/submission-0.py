class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        tmp =[]
        for i in range(len(arr)):
            max_cnt = -1
            for j in range(i+1,len(arr)):
                max_cnt = max(arr[j],max_cnt)
            tmp.append(max_cnt)
        return tmp
        