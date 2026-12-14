class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        memo = {}

        def dfs(i, coin):
            if (i,coin) in memo:
                return memo[(i,coin)]
            if i >= len(prices):
                return 0
            profit = prices[i]
            buy = 0 
            skip = 0
            sell = 0
            if not coin:
                buy = dfs(i + 1, True) - prices[i] 
            else:
                sell = dfs(i+2, False) + prices[i] 
            skip = dfs(i+1, coin) 
                
            profit = max(buy,skip, sell)
            memo[(i, coin)] = profit
            return memo[(i, coin)]

        return dfs(0, False)