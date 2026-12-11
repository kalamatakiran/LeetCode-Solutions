class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        a=[]
        t=0
        for i in nums:
            t+=i
            a.append(t)
        return a