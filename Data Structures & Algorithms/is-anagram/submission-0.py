class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False
        s = [i for i in s]
        t = [i for i in t]
        s.sort()
        t.sort()
        for index, item in enumerate(s):
            if item != t[index]:
                return False
        return True