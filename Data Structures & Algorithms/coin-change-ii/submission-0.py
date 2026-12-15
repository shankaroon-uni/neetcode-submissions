class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        memo = defaultdict(int)

        def dfs(i, total):
            if (i, total) in memo:
                return memo[(i,total)]
            if i > len(coins) - 1:
                return 0
            if total == amount:
                memo[(i,total)] += 1
                return memo[(i,total)] 
            elif total > amount:
                memo[(i,total)] = 0
                return memo[(i,total)] 
                
            memo[(i,total)] = dfs(i, total + coins[i]) + dfs(i+1, total)

            return memo[(i,total)]

        return dfs(0,0)