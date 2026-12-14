class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        _map = {}
        for item in strs:
            _set = [item[i] for i in range(len(item))]
            key = ''.join(sorted(_set))
            _list = _map.get(key, [])
            _list.append(item)
            _map[key] = _list
        items = []
        for key in _map.keys():
            items.append(_map[key])
        return items