class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        cnt={}
        for i in strs:
            temp=''.join(sorted(i))
            if temp not in cnt:
                cnt[temp]=[]
            cnt[temp].append(i)
        return list(cnt.values())
        