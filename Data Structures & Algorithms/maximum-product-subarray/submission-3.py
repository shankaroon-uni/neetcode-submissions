class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = nums[0]
        curMin = nums[0] 
        curMax = nums[0]

        for i in range(1, len(nums)):
            temp = curMax * nums[i]
            temp2 = curMin * nums[i]
            curMin = min(nums[i], temp2, temp)
            curMax = max(temp, nums[i], temp2)

            res = max(curMin, curMax, res)
            
           

        return res
