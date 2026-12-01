class Solution:
    def calnum(self,s: str):
        if s in "abcdefghijklmnopqrstuvwxyz01234567890":
            return True
        else:
            return False
    def isPalindrome(self, s: str) -> bool:
        sl=[]
        for i in s.lower():
            if self.calnum(i):
                sl.append(i)
        if sl==sl[::-1]:
            return True
        return False

