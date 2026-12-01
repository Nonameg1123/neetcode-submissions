class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        counts=defaultdict(int)
        for i in s:
            counts[i]+=1
        for i in t:
            counts[i]-=1
            if counts[i]<0:
                return False
        return True

        