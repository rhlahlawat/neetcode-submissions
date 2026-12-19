class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        B = [0]*256

        if len(s) != len(t):
            return False
        for i in range(len(s)):
            B[ord(s[i])-ord("a")] += 1
            B[ord(t[i])-ord("a")] -= 1

        for i in B:
            if i != 0:
                return False
                break
        return True