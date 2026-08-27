class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        letters1 = dict()
        letters2 = dict()

        if len(s) != len(t):
            return False

        for i in range(len(s)):
            letters1[s[i]] = letters1.get(s[i], 0) + 1
            letters2[t[i]] = letters2.get(t[i], 0) + 1

        if len(letters1) != len(letters2):
            return False

        for key in letters1:
            if letters1[key] != letters2.get(key, 0):
                return False

        return True
