class Solution:
    def isPalindrome(self, s: str) -> bool:
        sl=[]
        for i in s.lower():
            if i.isalnum():
                sl.append(i)
        if sl==sl[::-1]:
            return True
        return False

