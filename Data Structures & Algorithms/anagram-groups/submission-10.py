from collections import Counter

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        _map = {}
        for item in strs:
            counter = Counter(item)
            key = ''.join(sorted([ (i + str(counter[i])) for i in counter]))
            _map[key] = _map.get(key, []) + [item]
        return [i for i in _map.values()]
        