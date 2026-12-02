class Solution:
    def rob(self, nums: List[int]) -> int:
        memo = {}
        def dfs(index):
            if index >= len(nums):
                return 0
            if index in memo:
                return memo[index]
            memo[index] = nums[index] + max(dfs(index + 2), dfs(index + 3))
            return memo[index]
        return max(dfs(0), dfs(1))