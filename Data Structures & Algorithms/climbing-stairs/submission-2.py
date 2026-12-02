class Solution:
    def climbStairs(self, n: int) -> int:
        memo = {}

        def dfs(start):
            if start > n:
                return 0
            if start == n:
                memo[start] = 1
                return 1
            if start in memo:
                return memo[start]

            memo[start] = dfs(start + 2) + dfs(start + 1)
            
            return dfs(start + 2) + dfs(start + 1)
        
        return dfs(0)