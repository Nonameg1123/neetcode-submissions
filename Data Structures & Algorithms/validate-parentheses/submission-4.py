class Solution:
    def isValid(self, s: str) -> bool:
        if len(s)%2!=0:
            return False
        l=[]
        ck={
            '}':'{',
            ']':'[',
            ')':'('
        }
        for i in s:
            if i in "({[":
                l.append(i)
            elif i in ")]}":
                if not l or l[-1]!=ck[i]:
                    return False
                l.pop()
        if l:
            return False
        return True
