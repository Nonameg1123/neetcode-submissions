class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        chk=set()
        for i in nums:
            if i in chk:
                return True
            chk.add(i)
        return False


