class Solution:
    def numDecodings(self, s: str) -> int:
        memo = {}
        
        def dfs(l, r):
            if r >= len(s):
                return 0
            if s[l] == "0":
                return 0

            num = int(s[l:r+1])

            if num > 26:
                return 0
            if r == len(s) - 1:
                return 1
                
            if 0 < num <= 26 and (l,r) not in memo:
                memo[(l,r)] = dfs(r+1, r + 1) + dfs(r+1, r+2)
            return memo[(l,r)]
        return dfs(0, 0) + dfs(0,1)