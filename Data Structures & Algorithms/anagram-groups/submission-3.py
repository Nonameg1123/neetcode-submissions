class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        cnt={}
        for i in strs:
            
            if ''.join(sorted(i)) not in cnt:
                cnt[''.join(sorted(i))]=[]
            cnt[''.join(sorted(i))].append(i)
        return list(cnt.values())
        