class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        C=set(nums)
        if len(nums)!=len(C):
            return True
        else:
            return False
        