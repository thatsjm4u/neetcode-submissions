class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        left, right = 0, len(nums) - 1
        _map = {} 
        for index, item in enumerate(nums):
            # print(_map)
            if (target - item) in _map.keys():
                return sorted([index, _map[(target - item)][0]])
            _map[item] = _map.get(item, []) + [index] 
        # nums.sort()
        # print(_map, nums)
        # while left < right:
        #     firstHalf = target - nums[left]
        #     secondHalf = nums[right]
        #     if firstHalf == secondHalf:
        #         first, second = nums[left], nums[right]
        #         if (first == second):
        #             return (_map.get(first))[0:2]
        #         else:
        #             return sorted([_map[first][0], _map[second][0]])
        #     elif firstHalf < secondHalf:
        #         right -= 1
        #     else:
        #         left += 1
        