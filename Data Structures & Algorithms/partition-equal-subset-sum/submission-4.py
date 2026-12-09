class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        memo = {}
        s = 0

        for i in nums:
            s += i

        if s % 2 == 1:
            return False

        half = s/2

        def dfs(i, running):
            print("index: " ,i , " running: " ,running)
            if (i, running) in memo:
                return memo[(i, running)]
            if i >= len(nums):
                memo[(i,running)] = False
                return False
            cur =  nums[i] + running 
            print("index: " ,i ,"num: ", nums[i], " running: " ,running, "current : ", cur)

            if cur == half:
                memo[(i, running)] = True
                return True
            elif cur > half:
                memo[(i, running)] = False
                return False
            elif cur < half:
                for n in range(i+1, len(nums)):
                    if dfs(n, cur):
                        memo[(i, running)] = True
                        return True
                    else:
                        memo[(i, running)] = False
            memo[(i, running)] = False
            return memo[(i, running)]
        return dfs(0, 0) # as the 0 will be in either subset if true