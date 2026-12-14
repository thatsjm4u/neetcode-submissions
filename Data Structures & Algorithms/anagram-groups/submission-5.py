class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        _map = {}
        for item in strs:
            _set = [item[i] for i in range(len(item))]
            key = ''.join(sorted(_set))
            _map[key] = _map.get(key, []) + [item]
        return [i for i in _map.values()]