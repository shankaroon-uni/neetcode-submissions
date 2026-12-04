class Solution:
    def countSubstrings(self, s: str) -> int:
        res = 0

        def expand(l,r):
            val = 0
            while r < len(s) and l >= 0 and s[l] == s[r]:
                val += 1
                r += 1
                l -= 1
            return val
                
        for c in range(len(s)):
            r = c
            res += expand(c,r)
            res += expand(c,r+1)

        return res