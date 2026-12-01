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
        for i in range(len(sl)//2):
            if sl[i]!=sl[len(sl)-1-i]:
                return False
        
        return True

