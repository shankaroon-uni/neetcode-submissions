class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        memo = defaultdict(int)

        def dfs(i, x):
            if (i,x) in memo:
                return memo[(i,x)]
            if i == len(nums):
                return 0
            skip = dfs(i+1, x)
            take = 0
            if x == -1 or nums[i] > nums[x]:
                take = 1 + dfs(i+1,i)
            memo[i,x] = max(skip, take)
            return memo[(i,x)]

        return dfs(0, -1)