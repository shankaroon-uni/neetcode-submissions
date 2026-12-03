class Solution:
    def rob(self, nums: List[int]) -> int:
        memo = {}
        if len(nums) == 1:
            return nums[0]
            
        def dfs(index, flag):
            if index > len(nums) - 1 or (flag and index == len(nums)-1):
                return 0
            if (index,flag) in memo:
                return memo[(index,flag)]
            memo[(index, flag)] = max(dfs(index+1, flag), nums[index] + dfs(index + 2, flag))
            return memo[(index,flag)]
        return max(dfs(0, True), dfs(1,False))