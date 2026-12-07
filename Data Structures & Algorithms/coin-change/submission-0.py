class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo = {}
        if amount == 0:
            return 0

        def dfs(a):
            if a == 0:
                return 0
            if a < 0:
                return float("inf")
            if a in memo:
                return memo[a]
            count = float("inf")
            for i in range(len(coins)):
                cost = a - coins[i]
                count = min(count, 1 + dfs(cost))
            memo[a] = count
            return memo[a]

        res = dfs(amount)
        if res == float("inf"):
            return -1
        return res