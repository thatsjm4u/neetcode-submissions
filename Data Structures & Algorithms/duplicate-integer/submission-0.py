class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        self._hash = set(nums)
        return len(self._hash) < len(nums)