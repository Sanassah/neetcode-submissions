class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        #unique_array = set(nums)
        if len(set(nums)) != len(nums):
            return True
        return False