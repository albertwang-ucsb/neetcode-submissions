class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        length = len(nums)
        nums = set(nums)
        return length > len(nums)
        