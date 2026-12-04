class Solution:
    def isalnum(self,x):
        if '0'<=x<='9' or 'a'<=x<='z':
            return True
        else:
            return False
    def isPalindrome(self, s: str) -> bool:
        s=s.lower()
        s1=""
        for i in s:
            if self.isalnum(i):
                s1+=i
        l,r=0,len(s1)-1
        while l<r:
            if s1[l]!=s1[r]:
                return False
            l+=1
            r-=1
        return True
        