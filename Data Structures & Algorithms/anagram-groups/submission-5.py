class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        cnt=defaultdict(list)
        for i in strs:
            l=[0]*26
            for j in i:
                l[ord(j)-ord('a')]=l[ord(j)-ord('a')]+1
            cnt[tuple(l)].append(i)
        return list(cnt.values())
        