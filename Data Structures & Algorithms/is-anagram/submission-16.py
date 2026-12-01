class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        sHash, tHash = {}, {}
        for c in s:
            sHash[c] = sHash.get(c, 0) + 1
        for c in t:
            tHash[c] = tHash.get(c, 0) + 1
        print(sHash, tHash)
        return sHash == tHash