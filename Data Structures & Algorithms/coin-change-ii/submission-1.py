class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        memo = defaultdict(int)

        def dfs(i, total):
            if (i, total) in memo:
                return memo[(i,total)]
            if i > len(coins) - 1:
                return 0
            if total == amount:
                return 1
            elif total > amount:
                return 0
                
            memo[(i,total)] = dfs(i, total + coins[i]) + dfs(i+1, total)

            return memo[(i,total)]

        return dfs(0,0)