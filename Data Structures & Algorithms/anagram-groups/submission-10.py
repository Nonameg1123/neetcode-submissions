class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams=defaultdict(list)
        for words in strs:
            code=[0]*26
            for char in words:
                code[ord(char)-ord('a')]+=1
            anagrams[tuple(code)].append(words)
        return(list(anagrams.values()))