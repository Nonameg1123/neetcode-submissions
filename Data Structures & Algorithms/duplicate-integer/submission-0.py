class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        for i in range(len(nums)-1):
            print(nums[i])
            for j in range(i+1,len(nums)):
                print(nums[j])
                if nums[i]==nums[j]:
                    
                    return True
        return False        