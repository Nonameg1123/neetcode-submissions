class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        ss={}
        ts={}
        for i in s:
            if i in ss:
                ss[i]+=1
            else:
                ss[i]=1
        for i in t:
            if i in ts:
                ts[i]+=1
            else:
                ts[i]=1
        for j in ss:
            if j not in ts or ss[j]!=ts[j]:
                return False
        return True
        