class Solution:
    def longestPalindrome(self, s: str) -> str:
        res = ""

        for l in range(len(s)):
            r = l
            while r < len(s):
                string = s[l:r+1]
                if string == string[::-1]:
                    if len(string) >= len(res):
                        res = string
                r += 1


        return res