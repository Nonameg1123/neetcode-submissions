class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums=set(nums)
        longest=0
        for i in nums:
            if i-1 not in nums:
                length=1
                current=i
                while current+1 in nums:
                    length+=1
                    current+=1
                longest=max(length,longest)
        return longest
        