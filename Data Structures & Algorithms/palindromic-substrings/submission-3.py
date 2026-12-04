class Solution:
    def countSubstrings(self, s: str) -> int:
        res = 0

        for l in range(len(s)):
            r = l
            string = s[l:r+1]
            while r < len(s):
                if string == string[::-1]:
                    res += 1
                r += 1
                string = s[l:r+1]

        return res