class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        memo = defaultdict(int)
        directions = [[0, 1], [1,0]]
        def dfs(r, c):
            if r == m -1 and c == n-1:
                return 1
            elif r > m-1 or c > n-1:
                return 0
            if (r,c) in memo:
                return memo[r,c]
            memo[(r,c)] = 0
            for row, col in directions:
                newX = r + row
                newY = c + col
                
                memo[(r,c)] = memo[(r,c)] + dfs(newX,newY)
            return memo[(r,c)]
        return dfs(0,0)