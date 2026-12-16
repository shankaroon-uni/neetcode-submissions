class Solution:
    def canJump(self, nums: List[int]) -> bool:
        jump = True
        maximum = 0
        current = 0

        for i in range(len(nums)):
            if i > maximum:
                return False
            current = i + nums[i]
            maximum = max(current, maximum)

        return jump