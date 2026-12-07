import re
class Solution:
    def isPalindrome(self, s: str) -> bool:
        pat = r"[^A-Za-z0-9]"
        s = re.sub(pat,"",s).lower()
        # if len(s)<=1:
        #     return False
        if s == s[::-1]:
            return True
        else:
            return False
        