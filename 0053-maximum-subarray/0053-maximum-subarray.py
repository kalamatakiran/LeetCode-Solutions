class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        current_sum=nums[0]
        richest=nums[0]
        for i in range(1,len(nums)):
            if current_sum+nums[i]>nums[i]:
                current_sum=current_sum+nums[i]
            else:
                current_sum=nums[i]
            if current_sum>richest:
                richest=current_sum
        return richest
        
        
