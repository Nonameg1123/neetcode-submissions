class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        cnt={}
        for i in strs:
            temp=''.join(sorted(i))
            if temp not in cnt:
                cnt[temp]=[]
            cnt[temp].append(i)
        sol=[]
        for i in cnt:
            sol.append(cnt[i])
        return sol
        