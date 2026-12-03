class Solution:
    def longestPalindrome(self, s: str) -> str:
        res = ""
        def expand(l,r):
            temp = ""
            while r < len(s) and l >= 0 and r >= l:
                if s[l] == s[r]:
                    if (r-l+1) >= len(temp):
                        temp = s[l:r+1]
                    l -= 1
                    r += 1
                else:
                    break
            return temp
            
        for c in range(len(s)):
            odd = expand(c,c)
            even = expand(c,c+1)
            
            res = max(res, odd, even, key=len)
            

        return res