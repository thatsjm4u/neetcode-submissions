from collections import Counter

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        _map = {}
        for item in strs:
            counter = Counter(item)
            # key = ''.join(sorted([ (i + str(counter[i])) for i in counter]))
            # print(counter, chr(97))
            key = '.'.join([str(counter[chr(i)]) if chr(i) in counter.keys() else '0' for i in range(97, 123) ])
            # print(key, _map)
            if key not in _map:
                _map[key] = []
            _map[key].append(item)  
        return [i for i in _map.values()]
        