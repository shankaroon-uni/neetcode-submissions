class Solution:
    def countSubstrings(self, s: str) -> int:
        res = 0

        def expand(l,r):
            val = 0
            while r < len(s):
                string =  s[l:r+1]
                if string == string[::-1]:
                    val += 1
                r += 1
            return val
                
        for l in range(len(s)):
            r = l
            res += expand(l,r)

        return res