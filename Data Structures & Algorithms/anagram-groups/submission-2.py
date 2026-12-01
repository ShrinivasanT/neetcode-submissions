class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = {}
        arr=[]
        for i in strs:
            a_list = sorted(i)
            a = "".join(a_list)
            if a in d:
                d[a]+=[i]
            else:
                d[a]=[i]
        for i,j in d.items():
            arr += [j]
        return arr