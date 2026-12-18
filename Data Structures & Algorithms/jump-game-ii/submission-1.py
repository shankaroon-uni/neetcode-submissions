class Solution:
    def jump(self, nums: List[int]) -> int:
        maxDistance = 0
        curEnd = 0
        minJumps = 0
        for i in range(len(nums)-1):
            jump = nums[i] + i
            maxDistance = max(maxDistance, jump)
            if i == curEnd:
                minJumps += 1
                curEnd = maxDistance
            
        return minJumps