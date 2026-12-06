class Solution:

    def encode(self, strs: List[str]) -> str:
        s =""
        # print(strs)
        for i in strs:
            # print(i)
            s += "-!"+i
        #     print(s)
        # print(s.split("0"))
        return s
    

    def decode(self, s: str) -> List[str]:
        st = list(s.split("-!"))
        st.pop(0)
        return st
