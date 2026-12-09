class Solution:
    def maxProfit(self, nums: list[int]) -> int:
        n=len(nums)
        suum=0
        for i in range(n-1):
            ans=nums[i+1]-nums[i]
            if ans>0:
                suum+=ans
        return suum        