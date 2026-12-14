class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # self._hash = set(nums)
        # return len(self._hash) < len(nums)
        self._hash = set()
        for i in nums:
            if i in self._hash:
                return True
            self._hash.add(i)
        return False