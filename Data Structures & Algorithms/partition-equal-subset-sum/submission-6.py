class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        memo = {}
        s = 0

        for i in nums:
            s += i

        if s % 2 == 1:
            return False

        half = s//2

        def dfs(i, cur):
            if cur == half:
                return True

            if i == len(nums) or cur > half:
                return False

            if (i, cur) in memo:
                return memo[(i, cur)]

            take = dfs(i + 1, cur + nums[i])
            skip = dfs(i + 1, cur)

            memo[(i, cur)] = take or skip
            return memo[(i, cur)]
        return dfs(0, 0) 