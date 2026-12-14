class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # self._hash = set(nums)
        # return len(self._hash) < len(nums)
        # self._hash = set()
        # for i in nums:
        #     if i in self._hash:
        #         return True
        #     self._hash.add(i)
        # return False
        _hash = {}
        for i in nums:
            # print(_hash, i, _hash.get(i))
            if _hash.get(i) == None:
                _hash[i] = 1
            else:
                return True
        return False