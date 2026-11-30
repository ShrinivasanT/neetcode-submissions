class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sd={}
        td={}
        if len(s)==len(t):
            for i in range(len(s)):
                sletter = s[i]
                tletter = t[i]
                if tletter in td.keys():
                    td[tletter]+=1
                else:
                    td[tletter]=1
                if sletter in sd.keys():
                    sd[sletter]+=1
                else:
                    sd[sletter]=1

            res = True if sd==td else False
        else:
            res=False
        return res