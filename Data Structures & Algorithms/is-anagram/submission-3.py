class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False
        # s = [i for i in s]
        # t = [i for i in t]
        # s.sort()
        # t.sort()
        # for index, item in enumerate(s):
        #     if item != t[index]:
        #         return False
        # return True
        s_hash, t_hash = {}, {}
        for index in range(len(s)):
            if s_hash.get(s[index]) == None:
                s_hash[s[index]] = 1
            else:
                s_hash[s[index]] += 1
            if t_hash.get(t[index]) == None:
                t_hash[t[index]] = 1
            else:
                t_hash[t[index]] += 1
        if len(s_hash) != len(t_hash): return False
        for i in s_hash.keys():
            if t_hash.get(i) != s_hash.get(i):
                return False
        return True